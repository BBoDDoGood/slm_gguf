import os
import csv

def convert_csv_to_txt(domain_key: str, file_name: str = None):
    """
    csv 파일을 txt 파일로 변환 (도메인명 자동 추출)
    - domain_key: 도메인명 ex) domain1, domain2, domain3, domain4, domain5
    - file_name: 기본값 None이면 domainX_dataset.csv 사용
    """
    
    # 경로 설정
    base_dir = os.path.dirname(os.path.abspath(__file__))
    domain_dir = os.path.join(base_dir, "..", "dataset", domain_key)
    
    # 기본 파일명 지정
    if file_name is None:
        csv_file_name = f"{domain_key}_dataset.csv"
    else:
        csv_file_name = file_name
        
    csv_path = os.path.join(domain_dir, csv_file_name)
    txt_path = os.path.splitext(csv_path)[0] + ".txt"
    
    # 파일 열기 및 변환
    with open(csv_path, "r", encoding="utf-8") as csv_file, open(txt_path, "w", encoding="utf-8") as txt_file:
        reader = csv.DictReader(csv_file)
        
        # 첫 줄에서 도메인명 추출
        try:
            first_row = next(reader)
        except StopIteration:
            print(f"Error 데이터가 없는 csv: {csv_path}")
            return
        
        domain_name = first_row.get("Domain", domain_key)
        
        #첫 줄 처리
        input_txt = first_row["Input"].strip()
        output_txt = first_row["Output"].strip()
        full_input = f"[{domain_name}] {input_txt}"
        txt_file.write(f"### Input: {full_input}\n")
        txt_file.write(f"### Output: {output_txt}\n\n")
        
        # 나머지 줄 처리
        for row in reader:
            input_txt = row["Input"].strip()
            output_txt = row["Output"].strip()
            full_input = f"[{domain_name}] {input_txt}"
            txt_file.write(f"### Input: {full_input}\n")
            txt_file.write(f"### Output: {output_txt}\n\n")
            
    print(f"변환 완료: {txt_path}")
    
if __name__ == "__main__":
    convert_csv_to_txt("domain5")