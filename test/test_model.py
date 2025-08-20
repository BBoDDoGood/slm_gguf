#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
test_model.py
- 병합 모델(--model) 또는 베이스+LoRA(--base, --lora) 로드
- 학습 포맷(input : ... \n output :) 그대로 사용
- EOS에서 깔끔히 멈춤, 반복 억제 파라미터 포함
"""

import os
import argparse
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

# ===== 기본값 =====
DEFAULT_MODEL_DIR = "../outputs/qwen25-1p5b-qlora-merged"
DEFAULT_BASE_ID   = "Qwen/Qwen2.5-1.5B-Instruct"
DEFAULT_LORA_DIR  = "../outputs/qwen25-1p5b-qlora"

DEFAULT_PROMPT = (
    "input : [폐쇄시간 무단 출입 감지] 장소: 마트 복도, 인원: 3명, 객체유형: 사람, "
    "위험도: 중간, 일반 기준: 39초, 체류시간: 48초, 차이: 9초, 시간: 03:23\n"
    "output :"
)

def auto_select(model, base, lora):
    """아무 것도 지정 안 하면: merged > (base+lora) > base만"""
    if not model and not base and not lora:
        if os.path.isdir(DEFAULT_MODEL_DIR):
            return DEFAULT_MODEL_DIR, None, None
        elif os.path.isdir(DEFAULT_LORA_DIR):
            return None, DEFAULT_BASE_ID, DEFAULT_LORA_DIR
        else:
            return None, DEFAULT_BASE_ID, None
    return model, base, lora

def load_tokenizer(model_dir, base_id):
    tok_src = model_dir if model_dir else (base_id or DEFAULT_BASE_ID)
    tok = AutoTokenizer.from_pretrained(tok_src, trust_remote_code=True)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    return tok

def load_model(model_dir, base_id, lora_dir, dtype=torch.float16):
    """
    - model_dir 가 있으면 병합 모델로 로드
    - 아니면 base_id 로드 후 lora_dir 있으면 어댑터 로드
    """
    tok = load_tokenizer(model_dir, base_id)
    if torch.cuda.is_available():
        device_map = "auto"
    else:
        device_map = None
        dtype = None

    if model_dir:
        model = AutoModelForCausalLM.from_pretrained(
            model_dir, trust_remote_code=True, torch_dtype=dtype,
            low_cpu_mem_usage=True, device_map=device_map
        )
        used = f"merged={model_dir}"
    else:
        base = AutoModelForCausalLM.from_pretrained(
            base_id, trust_remote_code=True, torch_dtype=dtype,
            low_cpu_mem_usage=True, device_map=device_map
        )
        if lora_dir and os.path.isdir(lora_dir):
            model = PeftModel.from_pretrained(base, lora_dir)
            used = f"base={base_id}, lora={lora_dir}"
        else:
            model = base
            used = f"base={base_id}"

    model.eval()
    return tok, model, used

@torch.inference_mode()
def generate(tok, model, prompt,
             max_new_tokens=160, temperature=0.7, top_p=0.9,
             repetition_penalty=1.2, no_repeat_ngram_size=6, seed=42):
    if seed is not None:
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)

    # 학습과 동일하게 special tokens 없이 인코딩
    inputs = tok(prompt, return_tensors="pt", add_special_tokens=False)
    if torch.cuda.is_available():
        inputs = {k: v.cuda() for k, v in inputs.items()}

    out = model.generate(
        **inputs,
        do_sample=True,
        temperature=temperature,
        top_p=top_p,
        repetition_penalty=repetition_penalty,
        no_repeat_ngram_size=no_repeat_ngram_size,
        max_new_tokens=max_new_tokens,
        eos_token_id=tok.eos_token_id,     # EOS에서 정지
        pad_token_id=tok.eos_token_id,
    )
    text = tok.decode(out[0], skip_special_tokens=True)

    # 보기 좋게 'output :' 이후만 출력
    shown = text.split("output :")[-1].strip()
    return text, shown

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", help="병합(merged) 모델 경로")
    ap.add_argument("--base", help="베이스 모델 이름/경로", default=None)
    ap.add_argument("--lora", help="LoRA 어댑터 경로", default=None)
    ap.add_argument("--prompt", default=DEFAULT_PROMPT)
    ap.add_argument("--max-new-tokens", type=int, default=160)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--top-p", type=float, default=0.9)
    ap.add_argument("--repetition-penalty", type=float, default=1.2)
    ap.add_argument("--no-repeat-ngram-size", type=int, default=6)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    args.model, args.base, args.lora = auto_select(args.model, args.base, args.lora)
    tok, model, used = load_model(args.model, args.base, args.lora)
    print(f"✔️ 모델 소스: {used}")
    print("질문(학습 포맷):")
    print(args.prompt)

    full, shown = generate(
        tok, model, args.prompt,
        max_new_tokens=args.max_new_tokens,
        temperature=args.temperature,
        top_p=args.top_p,
        repetition_penalty=args.repetition_penalty,
        no_repeat_ngram_size=args.no_repeat_ngram_size,
        seed=args.seed,
    )

    print("\n=== 출력 (전체) ===")
    print(full)
    print("\n=== 출력 (output : 이후) ===")
    print("output :\n" + shown)

if __name__ == "__main__":
    main()
