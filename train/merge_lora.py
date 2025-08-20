#!/usr/bin/env python
import argparse, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--lora", required=True)
    ap.add_argument("--out",  required=True)
    args = ap.parse_args()

    tok = AutoTokenizer.from_pretrained(args.base, trust_remote_code=True)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token

    # fp16 베이스 로드(병합은 4bit 모델에선 불가)
    base = AutoModelForCausalLM.from_pretrained(
        args.base, trust_remote_code=True, torch_dtype=torch.float16, low_cpu_mem_usage=True, device_map="auto"
    )
    merged = PeftModel.from_pretrained(base, args.lora)
    merged = merged.merge_and_unload()

    merged.save_pretrained(args.out)
    tok.save_pretrained(args.out)
    print("✅ merged saved to:", args.out)

if __name__ == "__main__":
    main()
