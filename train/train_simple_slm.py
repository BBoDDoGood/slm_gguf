from transformers import AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments, EarlyStoppingCallback
from torch.utils.data import Dataset
import os

class QwenDataset(Dataset):
    def __init__(self, file_path, tokenizer, max_length=512):
        self.data = []
        with open(file_path, "r", encoding="utf-8") as f:
            raw = f.read().split("### Input:")[1:]

        for entry in raw:
            try:
                input_text, output_text = entry.strip().split("### Output:")
            except ValueError:
                continue

            prompt = "[사용자] " + input_text.strip()
            response = "[안내문] " + output_text.strip()
            full_text = prompt + "\n" + response

            tokenized = tokenizer(
                full_text,
                truncation=True,
                padding="max_length",
                max_length=max_length
            )
            tokenized["labels"] = tokenized["input_ids"].copy()
            self.data.append(tokenized)

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx]

def main():
    print("학습 준비 시작")

    # 현재 위치가 train/ 폴더이므로 상대 경로 기준
    model_name = "Qwen/Qwen2.5-0.5B-Instruct"
    data_path = "../dataset/domain5/domain5_dataset.txt"
    eval_data_path = "../dataset/domain5/domain5_eval.txt"
    model_save_path = "../model/slm_model"
    tokenizer_save_path = "../model/tokenizer"

    os.makedirs(model_save_path, exist_ok=True)
    os.makedirs(tokenizer_save_path, exist_ok=True)
    os.makedirs("../logs", exist_ok=True)

    print("토크나이저 로드 중...")
    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    print("모델 로드 중...")
    model = AutoModelForCausalLM.from_pretrained(model_name, trust_remote_code=True)

    print("데이터셋 준비 중...")
    train_dataset = QwenDataset(data_path, tokenizer)
    eval_dataset = QwenDataset(eval_data_path, tokenizer)

    print("학습 설정 구성 중...")
    training_args = TrainingArguments(
        output_dir=model_save_path,
        num_train_epochs=5,
        per_device_train_batch_size=1,
        gradient_accumulation_steps=2,
        learning_rate=5e-5,
        warmup_steps=50,
        eval_strategy="steps",
        eval_steps=200,
        save_strategy="steps",
        save_steps=200,
        save_total_limit=2,
        logging_dir="../logs",
        logging_steps=50,
        remove_unused_columns=False,
        report_to="none",
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False
    )

    print("Trainer 생성 중...")
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        tokenizer=tokenizer,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=3)]
    )

    print("학습 시작")
    trainer.train()  # 새로 시작

    print("모델 저장 중...")
    model.save_pretrained(model_save_path)
    tokenizer.save_pretrained(tokenizer_save_path)
    print("학습 완료")

if __name__ == "__main__":
    main()