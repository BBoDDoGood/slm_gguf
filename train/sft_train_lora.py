import os, argparse, torch, glob
from torch.utils.data import Dataset
from transformers import (
    AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments,
    EarlyStoppingCallback, BitsAndBytesConfig
)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

torch.backends.cuda.matmul.allow_tf32 = True
try:
    torch.set_float32_matmul_precision("high")
except Exception:
    pass

class PairDataset(Dataset):
    def __init__(self, file_path, tok, max_length=1024):
        self.rows = []
        if tok.pad_token is None:
            if tok.eos_token is None:
                tok.add_special_tokens({"eos_token": "<eos>"})
            tok.pad_token = tok.eos_token

        pad_id = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id

        with open(file_path, "r", encoding="utf-8") as f:
            raw = f.read().split("### Input:")[1:]

        for e in raw:
            if "### Output:" not in e:
                continue
            src, tgt = e.strip().split("### Output:", 1)

            prompt = "input : " + src.strip()
            resp   = "output : " + tgt.strip()

            eos = tok.eos_token or ""
            if eos and not resp.endswith(eos):
                resp = resp.rstrip() + " " + eos

            full = prompt + "\n" + resp

            p_ids = tok(prompt, add_special_tokens=False)["input_ids"]
            enc   = tok(
                full,
                add_special_tokens=False,
                truncation=True,
                padding="max_length",
                max_length=max_length
            )

            input_ids = enc["input_ids"]
            labels = [-100] * len(input_ids)
            start = min(len(p_ids), len(input_ids))
            labels[start:] = input_ids[start:]

            for i, tid in enumerate(input_ids):
                if tid == pad_id:
                    labels[i] = -100

            enc["labels"] = labels
            self.rows.append({k: torch.tensor(v) for k, v in enc.items()})

    def __len__(self):
        return len(self.rows)
    def __getitem__(self, i):
        return self.rows[i]

def latest_checkpoint_dir(out_dir: str):
    cks = sorted(
        glob.glob(os.path.join(out_dir, "checkpoint-*")),
        key=lambda p: int(p.split("-")[-1]) if p.split("-")[-1].isdigit() else -1
    )
    return cks[-1] if cks else None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="Qwen/Qwen2.5-1.5B-Instruct")
    ap.add_argument("--train", default="../dataset/domain5/domain5_dataset.txt")
    ap.add_argument("--eval",  default="../dataset/domain5/domain5_eval.txt")
    ap.add_argument("--out",   default="../outputs/qwen25-1p5b-qlora")
    ap.add_argument("--maxlen", type=int, default=1024)
    ap.add_argument("--bsz",    type=int, default=1)
    ap.add_argument("--ga",     type=int, default=8)
    ap.add_argument("--lr",     type=float, default=2e-4)
    ap.add_argument("--epochs", type=int, default=8)
    # ★ resume 옵션 추가
    ap.add_argument("--resume", default="none",
                    help="'auto'면 --out 안의 최신 checkpoint에서 재개, "
                         "'none'이면 새로 시작, 경로를 직접 주면 그 경로에서 재개")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    os.makedirs("../logs", exist_ok=True)

    world_size = int(os.environ.get("WORLD_SIZE", "1"))
    is_ddp = world_size > 1 or os.environ.get("LOCAL_RANK") is not None
    device_map = None if is_ddp else "auto"

    tok = AutoTokenizer.from_pretrained(args.base, trust_remote_code=True)
    special_tokens_added = False
    if tok.pad_token is None:
        if tok.eos_token is None:
            tok.add_special_tokens({"eos_token": "<eos>"})
            special_tokens_added = True
        tok.pad_token = tok.eos_token

    bnb = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.float16,
    )

    model = AutoModelForCausalLM.from_pretrained(
        args.base,
        trust_remote_code=True,
        quantization_config=bnb,
        low_cpu_mem_usage=True,
        device_map=device_map,
    )
    model.config.use_cache = False
    if hasattr(model, "gradient_checkpointing_enable"):
        model.gradient_checkpointing_enable()
    if special_tokens_added:
        model.resize_token_embeddings(len(tok))

    lora = LoraConfig(
        r=16, lora_alpha=32, lora_dropout=0.05, bias="none",
        task_type="CAUSAL_LM",
        target_modules=["q_proj","k_proj","v_proj","o_proj","up_proj","down_proj","gate_proj"],
    )
    model = prepare_model_for_kbit_training(model)
    model = get_peft_model(model, lora)

    train_ds = PairDataset(args.train, tok, max_length=args.maxlen)
    eval_ds  = PairDataset(args.eval,  tok, max_length=args.maxlen)
    if len(train_ds) == 0:
        raise RuntimeError(f"Empty train dataset: {args.train}")

    targs = TrainingArguments(
        output_dir=args.out,
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.bsz,
        per_device_eval_batch_size=args.bsz,
        gradient_accumulation_steps=args.ga,
        learning_rate=args.lr,
        warmup_steps=100,
        weight_decay=0.0,
        max_grad_norm=1.0,
        eval_strategy="steps",
        eval_steps=100,
        save_strategy="steps",
        save_steps=100,
        save_total_limit=2,
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False,
        logging_dir="../logs",
        logging_steps=25,
        report_to="tensorboard",
        seed=42,
        remove_unused_columns=False,
        dataloader_pin_memory=True,
        dataloader_num_workers=4,
        dataloader_drop_last=False,
        bf16=False,
        fp16=True,
        gradient_checkpointing=True,
        ddp_find_unused_parameters=False,
        optim="paged_adamw_8bit",
    )

    trainer = Trainer(
        model=model,
        args=targs,
        train_dataset=train_ds,
        eval_dataset=eval_ds,
        tokenizer=tok,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=3)],
    )

    # resume 처리
    resume_path = None
    if args.resume and args.resume.lower() != "none":
        if args.resume.lower() == "auto":
            resume_path = latest_checkpoint_dir(args.out)
        else:
            resume_path = args.resume
        if resume_path and os.path.isdir(resume_path):
            print(f"[INFO] Resume from: {resume_path}")
        else:
            print("[INFO] No checkpoint found. Start fresh.")
            resume_path = None

    trainer.train(resume_from_checkpoint=resume_path)

    trainer.model.save_pretrained(args.out)
    tok.save_pretrained(args.out)
    print("✅ QLoRA 학습 완료:", args.out)

if __name__ == "__main__":
    main()
