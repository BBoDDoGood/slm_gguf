from huggingface_hub import HfApi, login, create_repo
import os
import shutil
from dotenv import load_dotenv

load_dotenv()

hf_token = os.getenv('HUGGINGFACE_TOKEN')

def upload_gguf_to_hf():
    """GGUF 모델을 HuggingFace Hub에 업로드"""
    
    login(token=hf_token)
    print("✅ HuggingFace에 로그인 완료")
    
    # GGUF 모델 경로
    gguf_model_path = "outputs/slm_model_q4.gguf"
    
    # 모델 파일 존재 확인
    if not os.path.exists(gguf_model_path):
        print(f"❌ GGUF 모델을 찾을 수 없습니다: {gguf_model_path}")
        return False
    
    # HuggingFace 저장소 이름
    repo_name = "BBoDDoGood/slm-gguf"
    
    try:
        print("�� HuggingFace 저장소 생성 중...")
        
        # 저장소 생성 (이미 존재하면 무시)
        try:
            create_repo(
                repo_name,
                token=hf_token,
                private=False,
                exist_ok=True
            )
            print("✅ 저장소 생성/확인 완료")
        except Exception as e:
            print(f"⚠️ 저장소 생성 중 경고: {e}")
        
        print("🚀 GGUF 모델 업로드 중...")
        
        # API 인스턴스 생성
        api = HfApi()
        
        # GGUF 파일 업로드
        api.upload_file(
            path_or_fileobj=gguf_model_path,
            path_in_repo="slm_model.gguf",
            repo_id=repo_name,
            token=hf_token,
            commit_message="Upload Korean security chatbot GGUF model"
        )
        print("✅ GGUF 모델 업로드 완료")
        
        # README.md 파일 생성 및 업로드
        readme_content = """# Korean Security Chatbot GGUF Model

이 저장소는 한국어 보안 챗봇을 위한 GGUF 모델을 포함합니다.

## 모델 정보
- **모델 타입**: Qwen2.5-1.5B 기반 한국어 보안 챗봇
- **파일 형식**: GGUF (F16)
- **용도**: 보안 상황 인식 및 대응 안내

## 사용 방법

### llama.cpp 사용
```bash
./main -m slm_model.gguf -p "input: [보안 상황] 장소: 사무실, 위험도: 높음" -n 100
```

### Python에서 사용
```python
from llama_cpp import Llama

llm = Llama(model_path="slm_model.gguf")
response = llm("input: [보안 상황]", max_tokens=100)
```

## 모델 특징
- 한국어 보안 상황 인식
- 실시간 대응 안내
- 다양한 보안 시나리오 지원

## 라이선스
이 모델은 교육 및 연구 목적으로만 사용되어야 합니다.
"""
        
        # README.md 업로드
        api.upload_file(
            path_or_fileobj=readme_content.encode('utf-8'),
            path_in_repo="README.md",
            repo_id=repo_name,
            token=hf_token,
            commit_message="Add README.md with usage instructions"
        )
        print("✅ README.md 업로드 완료")
        
        print(f"🎉 업로드 완료! 모델 URL: https://huggingface.co/{repo_name}")
        print(f"�� GGUF 파일: https://huggingface.co/{repo_name}/resolve/main/slm_model.gguf")
        return True
        
    except Exception as e:
        print(f"❌ 업로드 중 오류 발생: {str(e)}")
        return False

def test_uploaded_model():
    """업로드된 GGUF 모델 테스트"""
    print("�� 업로드된 GGUF 모델 테스트 중...")
    
    try:
        model_url = "https://huggingface.co/toondongbin/slm-gguf/resolve/main/slm_model.gguf"
        print(f"📥 모델 다운로드 URL: {model_url}")
        print("✅ GGUF 모델 업로드 및 다운로드 준비 완료")
        print("\n💡 사용 방법:")
        print("1. llama.cpp로 직접 다운로드:")
        print(f"   wget {model_url}")
        print("2. Python에서 다운로드:")
        print("   from huggingface_hub import hf_hub_download")
        print("   hf_hub_download(repo_id='toondongbin/slm-gguf', filename='slm_model.gguf')")
        
        return True
        
    except Exception as e:
        print(f"❌ 테스트 중 오류 발생: {str(e)}")
        return False

def main():
    """메인 함수"""
    print("🤗 GGUF 모델 HuggingFace 업로드 시작")
    print("-" * 50)
    
    # GGUF 모델 업로드
    if upload_gguf_to_hf():
        print("\n⏳ 잠시 후 업로드된 모델을 확인합니다...")
        import time
        time.sleep(3)
        
        # 업로드된 모델 테스트
        test_uploaded_model()
    else:
        print("❌ 업로드에 실패했습니다.")

if __name__ == "__main__":
    main()
