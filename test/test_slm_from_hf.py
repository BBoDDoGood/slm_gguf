from transformers import AutoTokenizer, AutoModelForCausalLM
from huggingface_hub import login
import torch

login(token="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")

model_name = "toondongbin/slm-test"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

input_text = "### Input: [폐쇄시간 무단 출입 감지] 시간: 01:06, 위험도: 중간, 인원: 1명, 정상 기준: 50초, 장소: 공장, 객체유형: 사람, 체류시간: 65초, 차이: 15초"

inputs = tokenizer(input_text, return_tensors="pt")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)
inputs = {k: v.to(device) for k, v in inputs.items()}

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_new_tokens=100,
        do_sample=False,
        pad_token_id=tokenizer.eos_token_id
    )

print("결과:")
print(tokenizer.decode(outputs[0], skip_special_tokens=True))