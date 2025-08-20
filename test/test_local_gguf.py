from llama_cpp import Llama
import os

def simple_gguf_test():
    """간단한 GGUF 테스트"""
    
    # GGUF 파일 경로 (직접 지정)
    gguf_path = "../outputs/slm_model_q8_0.gguf"  # 실제 경로로 수정
    
    if not os.path.exists(gguf_path):
        print(f"❌ GGUF 파일을 찾을 수 없습니다: {gguf_path}")
        
        # 다른 가능한 경로들 확인
        possible_paths = [
            "./outputs/slm_model_q4.gguf"
        ]
        
        print("🔍 다른 가능한 경로들:")
        for path in possible_paths:
            if os.path.exists(path):
                size_mb = os.path.getsize(path) / (1024**2)
                print(f"   ✅ {path} ({size_mb:.1f} MB)")
                gguf_path = path
                break
        else:
            print("❌ 사용 가능한 GGUF 파일을 찾을 수 없습니다.")
            return
    
    try:
        print(f"🔄 GGUF 모델 로드 중: {os.path.basename(gguf_path)}")
        
        # GGUF 모델 로드
        llm = Llama(
            model_path=gguf_path,
            n_ctx=4096,
            n_threads=8,
            n_gpu_layers=0
        )
        
        print("✅ GGUF 모델 로드 완료")
        
        # 테스트 입력
        test_input = "[폐쇄시간 무단 출입 감지] 장소: 약국 입구, 차이: 8초, 객체유형: 사람, 위험도: 낮음, 시간: 03:02, 체류시간: 39초, 허용 기준: 31초, 인원: 4명"
        
        print(f"\n📝 테스트 입력: {test_input}")
        
        # 추론
        response = llm(
            test_input,
            max_tokens=256,
            temperature=0.7,
            top_p=0.9
        )
        
        if 'choices' in response and len(response['choices']) > 0:
            generated_text = response['choices'][0]['text']
            print(f"🤖 응답: {generated_text}")
        else:
            print("❌ 응답 생성 실패")
        
        print("\n✅ GGUF 테스트 완료!")
        
    except Exception as e:
        print(f"❌ GGUF 테스트 실패: {str(e)}")

if __name__ == "__main__":
    simple_gguf_test()
