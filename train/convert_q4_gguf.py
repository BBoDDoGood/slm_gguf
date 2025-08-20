import os
import subprocess
import sys

def convert_with_best_option():
    """가장 좋은 옵션으로 변환"""
    
    model_path = "../outputs/qwen25-1p5b-merged"
    
    # 지원되는 옵션들
    options = [
        ("q8_0", "8비트 양자화 - CPU 최적화"),
        ("tq2_0", "2비트 양자화 - 극한 경량화"),
        ("f16", "16비트 부동소수점 - GPU 최적화")
    ]
    
    print("🔧 최적 GGUF 변환 시작")
    print("=" * 50)
    
    for option, description in options:
        output_file = f"../outputs/slm_model_{option}.gguf"
        
        print(f"\n🔄 {option} 변환 중... ({description})")
        
        try:
            convert_cmd = [
                sys.executable, "llama.cpp/convert_hf_to_gguf.py",
                model_path,
                "--outfile", output_file,
                "--outtype", option
            ]
            
            print(f"실행 명령어: {' '.join(convert_cmd)}")
            
            result = subprocess.run(convert_cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"✅ {option} 변환 완료!")
                
                # 파일 크기 확인
                if os.path.exists(output_file):
                    file_size_mb = os.path.getsize(output_file) / (1024**2)
                    print(f"📁 파일 크기: {file_size_mb:.1f} MB")
                    
                    # 원본과 비교
                    try:
                        original_size = 0
                        for root, dirs, files in os.walk(model_path):
                            for file in files:
                                if file.endswith(('.bin', '.safetensors')):
                                    file_path = os.path.join(root, file)
                                    original_size += os.path.getsize(file_path)
                        original_size_mb = original_size / (1024**2)
                        
                        compression_ratio = ((original_size_mb - file_size_mb) / original_size_mb * 100)
                        print(f"�� 압축률: {compression_ratio:.1f}%")
                        
                    except:
                        pass
                else:
                    print(f"⚠️ {option} 파일이 생성되지 않았습니다.")
                    
            else:
                print(f"❌ {option} 변환 실패: {result.stderr}")
                
        except Exception as e:
            print(f"❌ {option} 변환 중 오류: {str(e)}")
    
    print("\n🎉 모든 변환 완료!")
    print("📁 생성된 파일들:")
    
    for option, _ in options:
        output_file = f"../outputs/slm_model_{option}.gguf"
        if os.path.exists(output_file):
            size_mb = os.path.getsize(output_file) / (1024**2)
            print(f"   slm_model_{option}.gguf: {size_mb:.1f} MB")

def main():
    """메인 함수"""
    convert_with_best_option()

if __name__ == "__main__":
    main()
