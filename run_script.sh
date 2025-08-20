set -e

START_TIME=$(date +%s)

echo "전체 워크플로우 시작"
echo "시작 시간: $(date)"
echo "=================================================="

# 1단계: SFT LoRA 학습
echo "1단계: SFT LoRA 학습 시작"

# 학습 파라미터 설정
EPOCHS=${1:-8}           # 기본값: 8
BATCH_SIZE=${2:-1}       # 기본값: 1
GRAD_ACCUM=${3:-8}       # 기본값: 8
LEARNING_RATE=${4:-2e-4} # 기본값: 2e-4

echo "  - 에포크: $EPOCHS"
echo "  - 배치 크기: $BATCH_SIZE"
echo "  - 그래디언트 누적: $GRAD_ACCUM"
echo "  - 학습률: $LEARNING_RATE"

MY_MODEL="my_model"

# SFT LoRA 학습 실행
python train/sft_train_lora.py \
    --base "Qwen/Qwen2.5-1.5B-Instruct" \
    --train "dataset/domain5/domain5_dataset.txt" \
    --eval "dataset/domain5/domain5_eval.txt" \
    --out "outputs/${MY_MODEL}" \
    --epochs $EPOCHS \
    --bsz $BATCH_SIZE \
    --ga $GRAD_ACCUM \
    --lr $LEARNING_RATE \
    --maxlen 1024

if [ $? -eq 0 ]; then
    echo "SFT LoRA 학습 완료!"
else
    log_error "SFT LoRA 학습 실패!"
    exit 1
fi

# 2단계: LoRA 병합
echo "2단계: LoRA 병합 시작"

python train/merge_lora.py \
    --base "Qwen/Qwen2.5-1.5B-Instruct" \
    --lora "outputs/${MY_MODEL}" \
    --out "outputs/qwen25-1p5b-merged"

if [ $? -eq 0 ]; then
    log_success "LoRA 병합 완료!"
else
    log_error "LoRA 병합 실패!"
    exit 1
fi

# 3단계: GGUF 변환
echo "3단계: GGUF 변환 시작"

python train/convert_gguf.py

if [ $? -eq 0 ]; then
    log_success "GGUF 변환 완료!"
else
    log_error "GGUF 변환 실패!"
    exit 1
fi

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))
HOURS=$((DURATION / 3600))
MINUTES=$(((DURATION % 3600) / 60))
SECONDS=$((DURATION % 60))

echo "=================================================="
echo "전체 워크플로우 완료!"
echo "완료 시간: $(date)"
echo "총 소요 시간: ${HOURS}시간 ${MINUTES}분 ${SECONDS}초"

echo ""
echo "생성된 파일들:"
if [ -d "outputs/${MY_MODEL}" ]; then
    echo "  ✅ LoRA 모델: outputs/qwen25-1p5b-qlora"
fi

if [ -d "outputs/qwen25-1p5b-merged" ]; then
    echo "  ✅ 병합된 모델: outputs/qwen25-1p5b-merged"
fi

for file in outputs/slm_model_*.gguf; do
    if [ -f "$file" ]; then
        SIZE=$(du -h "$file" | cut -f1)
        echo "  ✅ GGUF 모델: $file ($SIZE)"
    fi
done

echo ""
echo "🎉 모든 작업이 성공적으로 완료되었습니다!"
