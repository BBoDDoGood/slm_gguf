# Korean Security Chatbot 🔐

한국어 보안 상황 안내 챗봇 모델

## 📋 모델 정보
- **베이스 모델**: Qwen/Qwen2.5-0.5B-Instruct
- **특화 도메인**: 보안 상황 감지 및 안내
- **언어**: 한국어
- **데이터셋**: 보안 상황 시나리오 1,000+ 샘플
- **HuggingFace 모델**: [toondongbin/slm-test](https://huggingface.co/toondongbin/slm-test)

## 🚀 사용법

### 로컬에서 학습
```bash
cd train
python train_simple_slm.py
```

### HuggingFace에서 모델 사용
```python
from transformers import AutoTokenizer, AutoModelForCausalLM

model_name = "toondongbin/slm-test"
tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(model_name, trust_remote_code=True)

# 입력 예시
input_text = "[사용자] [폐쇄시간 무단 출입 감지] 시간: 02:30, 인원: 2명, 장소: 사무실, 위험도: 높음"
inputs = tokenizer(input_text, return_tensors="pt")

# 생성
outputs = model.generate(
    inputs.input_ids,
    max_length=inputs.input_ids.shape[1] + 100,
    temperature=0.7,
    do_sample=True,
    pad_token_id=tokenizer.eos_token_id
)

response = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(response)
```

### 추론 테스트
```bash
cd test
python test_slm_from_hf.py
```

## 📁 파일 구조
```
chatbot/
├── train/              # 학습 코드
│   └── train_simple_slm.py
├── test/               # 테스트 코드
│   └── test_slm_from_hf.py
├── dataset/            # 데이터셋
│   ├── domain1/
│   ├── domain2/
│   └── ...
├── common/             # 유틸리티
│   ├── domain5_generator.py
│   └── ...
├── inference/          # 추론 코드
├── model/              # 학습된 모델 (로컬)
└── logs/               # 학습 로그
```

## 📊 데이터셋 정보
- **Domain 5**: 폐쇄시간 무단 출입 감지 시나리오
- **훈련 데이터**: 1,000 샘플
- **평가 데이터**: 200 샘플
- **형식**: Input-Output 쌍

## ⚙️ 학습 설정
- **에포크**: 5
- **배치 크기**: 1 (gradient accumulation: 2)
- **학습률**: 5e-5
- **최대 토큰 길이**: 512
- **조기 종료**: 3번의 patience

## 🔧 설치 요구사항
```bash
pip install transformers torch huggingface_hub
```

## 📄 라이선스
MIT License

## 👥 기여자
- [yoondongbin](https://github.com/yoondongbin)

---

**참고**: 이 모델은 보안 상황 안내를 위한 특화 모델입니다. 실제 보안 시스템에 적용 시에는 충분한 테스트가 필요합니다.
