#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
HuggingFace Hub에 모델 업로드 스크립트
"""

from huggingface_hub import HfApi, login
from transformers import AutoTokenizer, AutoModelForCausalLM
import os
import sys

def upload_model_to_hf():
    """훈련된 모델을 HuggingFace Hub에 업로드"""
    
    # HuggingFace 토큰으로 로그인
    hf_token = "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"
    login(token=hf_token)
    print("✅ HuggingFace에 로그인 완료")
    
    # 로컬 모델 경로
    model_path = "./model/slm_model"
    tokenizer_path = "./model/tokenizer"
    
    # 모델 파일 존재 확인
    if not os.path.exists(model_path):
        print(f"❌ 모델 경로를 찾을 수 없습니다: {model_path}")
        print("먼저 train/train_simple_slm.py를 실행하여 모델을 학습시켜주세요.")
        return False
        
    if not os.path.exists(tokenizer_path):
        print(f"❌ 토크나이저 경로를 찾을 수 없습니다: {tokenizer_path}")
        return False
    
    # HuggingFace 저장소 이름
    repo_name = "toondongbin/slm-test"
    
    try:
        print("🔄 모델과 토크나이저 로드 중...")
        model = AutoModelForCausalLM.from_pretrained(model_path, trust_remote_code=True)
        tokenizer = AutoTokenizer.from_pretrained(tokenizer_path, trust_remote_code=True)
        print("✅ 모델 로드 완료")
        
        print("🚀 HuggingFace Hub에 업로드 중...")
        
        # 모델 업로드
        model.push_to_hub(
            repo_name,
            token=hf_token,
            commit_message="Upload Korean security chatbot model",
            private=False
        )
        print("✅ 모델 업로드 완료")
        
        # 토크나이저 업로드
        tokenizer.push_to_hub(
            repo_name,
            token=hf_token,
            commit_message="Upload tokenizer for Korean security chatbot"
        )
        print("✅ 토크나이저 업로드 완료")
        
        print(f"🎉 업로드 완료! 모델 URL: https://huggingface.co/{repo_name}")
        return True
        
    except Exception as e:
        print(f"❌ 업로드 중 오류 발생: {str(e)}")
        return False

def test_uploaded_model():
    """업로드된 모델 테스트"""
    print("🧪 업로드된 모델 테스트 중...")
    
    try:
        model_name = "toondongbin/slm-test"
        
        print("🔄 HuggingFace에서 모델 다운로드 중...")
        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(model_name, trust_remote_code=True)
        print("✅ 모델 다운로드 완료")
        
        # 테스트 입력
        test_input = "[사용자] [폐쇄시간 무단 출입 감지] 시간: 02:30, 인원: 2명, 장소: 사무실, 위험도: 높음"
        
        print("🔄 추론 테스트 중...")
        inputs = tokenizer(test_input, return_tensors="pt")
        
        # 생성
        outputs = model.generate(
            inputs.input_ids,
            max_length=inputs.input_ids.shape[1] + 100,
            temperature=0.7,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )
        
        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print("✅ 추론 테스트 완료")
        print("\n" + "="*50)
        print("📝 테스트 결과:")
        print(f"입력: {test_input}")
        print(f"출력: {response}")
        print("="*50)
        
        return True
        
    except Exception as e:
        print(f"❌ 테스트 중 오류 발생: {str(e)}")
        return False

def main():
    """메인 함수"""
    print("🤗 HuggingFace 모델 업로드 시작")
    print("-" * 50)
    
    # 모델 업로드
    if upload_model_to_hf():
        print("\n⏳ 잠시 후 업로드된 모델을 테스트합니다...")
        import time
        time.sleep(5)  # 업로드 완료 대기
        
        # 업로드된 모델 테스트
        test_uploaded_model()
    else:
        print("❌ 업로드에 실패했습니다.")
        sys.exit(1)

if __name__ == "__main__":
    main()
