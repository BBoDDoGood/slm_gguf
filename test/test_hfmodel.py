from huggingface_hub import hf_hub_download
from llama_cpp import Llama
import os
import time

class GGUFModelTester:
    def __init__(self, repo_id="BBoDDoGood/slm-gguf"):
        """GGUF 모델 테스터 초기화"""
        self.repo_id = repo_id
        self.model_path = None
        self.llm = None
        
    def download_model(self):
        """GGUF 모델 다운로드"""
        try:
            print(f"📥 {self.repo_id}에서 GGUF 모델 다운로드 중...")
            
            # GGUF 파일 다운로드
            self.model_path = hf_hub_download(
                repo_id=self.repo_id,
                filename="slm_model.gguf",  # 실제 파일명 확인 필요
                local_dir="./downloaded_models"
            )
            
            print(f"✅ 모델 다운로드 완료: {self.model_path}")
            return True
            
        except Exception as e:
            print(f"❌ 모델 다운로드 실패: {str(e)}")
            
            # 다른 파일명으로 시도
            try:
                print("🔄 다른 파일명으로 시도 중...")
                
                # 저장소의 파일 목록 확인
                from huggingface_hub import list_repo_files
                files = list_repo_files(self.repo_id)
                gguf_files = [f for f in files if f.endswith('.gguf')]
                
                if gguf_files:
                    print(f"📁 사용 가능한 GGUF 파일: {gguf_files}")
                    
                    # 첫 번째 GGUF 파일 다운로드
                    self.model_path = hf_hub_download(
                        repo_id=self.repo_id,
                        filename=gguf_files[0],
                        local_dir="./downloaded_models"
                    )
                    
                    print(f"✅ 모델 다운로드 완료: {self.model_path}")
                    return True
                else:
                    print("❌ GGUF 파일을 찾을 수 없습니다.")
                    return False
                    
            except Exception as e2:
                print(f"❌ 대안 다운로드도 실패: {str(e2)}")
                return False
    
    def load_model(self, n_ctx=4096, n_threads=None, n_gpu_layers=0):
        """모델 로드"""
        if not self.model_path:
            print("❌ 모델이 다운로드되지 않았습니다.")
            return False
            
        try:
            print(f"🔄 GGUF 모델 로드 중: {self.model_path}")
            
            # CPU 스레드 수 자동 설정
            if n_threads is None:
                import multiprocessing
                n_threads = multiprocessing.cpu_count()
            
            print(f"💻 CPU 스레드 수: {n_threads}")
            
            # llama-cpp-python으로 GGUF 모델 로드
            self.llm = Llama(
                model_path=self.model_path,
                n_ctx=n_ctx,
                n_threads=n_threads,
                n_gpu_layers=n_gpu_layers,
                n_batch=512,
                verbose=False
            )
            
            print("✅ GGUF 모델 로드 완료")
            return True
            
        except Exception as e:
            print(f"❌ 모델 로드 실패: {str(e)}")
            return False
    
    def test_basic_inference(self):
        """기본 추론 테스트"""
        if not self.llm:
            print("❌ 모델이 로드되지 않았습니다.")
            return False
        
        try:
            print("\n 기본 추론 테스트 시작...")
            
            # 테스트 입력들
            test_inputs = [
                "[폐쇄시간 무단 출입 감지] 장소: 마트 복도, 인원: 3명, 객체유형: 사람, 위험도: 중간, 일반 기준: 39초, 체류시간: 48초, 차이: 9초, 시간: 03:23",
                "[화재 감지] 장소: 3층 사무실, 연기 감지, 위험도: 높음, 시간: 14:30"
            ]
            
            for i, test_input in enumerate(test_inputs, 1):
                print(f"\n📝 테스트 {i}: {test_input}")
                
                start_time = time.time()
                
                # 추론 실행
                response = self.llm(
                    test_input,
                    max_tokens=150,
                    temperature=0.7,
                    top_p=0.9,
                    repeat_penalty=1.2,
                    stop=["###", "\n\n"]
                )
                
                end_time = time.time()
                inference_time = end_time - start_time
                
                # 응답 추출
                if 'choices' in response and len(response['choices']) > 0:
                    generated_text = response['choices'][0]['text']
                    print(f"입력: {test_input}")
                    print(f"출력: {generated_text}")
                    print(f"⚡ 추론 시간: {inference_time:.2f}초")
                else:
                    print("❌ 응답 생성 실패")
                
                print("-" * 50)
            
            return True
            
        except Exception as e:
            print(f"❌ 기본 추론 테스트 실패: {str(e)}")
            return False

def main():
    """메인 함수"""
    print(" GGUF 모델 다운로드 및 테스트 시작")
    print("=" * 60)
    
    # 저장소 ID 입력
    repo_id = input("테스트할 GGUF 모델 저장소 ID를 입력하세요 (기본: BBoDDoGood/slm-gguf): ").strip()
    if not repo_id:
        repo_id = "BBoDDoGood/slm-gguf"
    
    # 테스터 초기화
    tester = GGUFModelTester(repo_id)
    
    # 1단계: 모델 다운로드
    if not tester.download_model():
        print("❌ 모델 다운로드에 실패했습니다.")
        return
    
    # 2단계: 모델 로드
    if not tester.load_model():
        print("❌ 모델 로드에 실패했습니다.")
        return
    
    # 3단계: 테스트 실행
    print("\n�� 모델 테스트 시작...")
    tester.test_basic_inference()
    
    print("\n🎉 모든 테스트 완료!")

if __name__ == "__main__":
    main()
