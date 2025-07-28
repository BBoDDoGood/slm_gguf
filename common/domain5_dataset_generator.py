import csv
import os
from domain5_generator import Domain5Generator

def generate_dataset(data_number: int = 1000, file_name: str = "domain5_dataset.csv") -> None:
    """
    domain5 데티어셋 생성기

    Args:
        data_number (int): 생성할 데이터 개수 (기본값: 1000)
        file_name (str): 저장할 파일 이름 (기본값: domain5_dataset.csv)
    """
    # 제너레이터 초기화
    generator = Domain5Generator()
    rows = []
    
    # 데이터 생성
    for _ in range(data_number):
        input_text, meta = generator.generator_input()
        output_text = generator.generator_output(meta)
        
        rows.append([
            input_text,
            output_text.replace("\n", " "),
            generator.domain
        ])
        
        # 절대 경로 저장 경로 설정
        base_dir = os.path.dirname(os.path.abspath(__file__))
        save_dir = os.path.join(base_dir, "..", "dataset", "domain5")
        
        os.makedirs(save_dir, exist_ok=True)
        
        save_path = os.path.join(save_dir, file_name)
        
        # csv 저장
        with open(save_path, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, quoting=csv.QUOTE_ALL)
            writer.writerow(["Input", "Output", "Domain"])
            writer.writerows(rows)
            
    print(f"데이터 생성 완료: {save_path} (총 {data_number}개)")
        
if __name__ == "__main__":
    generate_dataset() # 원하면 generate_dataset(3000) 으로 3000개 생성