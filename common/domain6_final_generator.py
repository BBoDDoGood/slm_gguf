#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random
import csv
import os
import re
from typing import List, Dict, Tuple

class Domain6GeneratorV10:
    def __init__(self):
        self.domain = "안전장비 미착용 감지"
        
        # 직업별 작업 매핑 (현실적 조합)
        self.job_work_mapping = {
            "제조작업자": ["생산", "제조", "가공"],
            "조립공": ["조립", "부품조립"],
            "포장공": ["포장", "출하준비"],
            "품질검사원": ["검사", "품질관리"],
            "생산직": ["생산", "라인작업"],
            "건설작업자": ["건설", "시공"],
            "현장작업자": ["시공", "현장작업"],
            "시공자": ["시공", "설치"],
            "건설기사": ["건설", "설계"],
            "토목기사": ["토목", "기초공사"],
            "용접공": ["용접", "금속작업"],
            "절단공": ["절단", "재료절단"],
            "도장공": ["도장", "표면처리"],
            "배관공": ["배관", "설비설치"],
            "전기기사": ["전기", "전기설비"],
            "관리자": ["관리", "감독"],
            "점검원": ["점검", "상태점검"],
            "검사원": ["검사", "안전검사"],
            "안전관리자": ["안전관리", "안전점검"],
            "현장관리자": ["현장관리", "작업관리"],
            "운반원": ["운반", "이송"],
            "청소원": ["청소", "정리"],
            "정비원": ["정비", "장비점검"],
            "보수공": ["보수", "수리"],
            "유지보수원": ["유지보수", "설비관리"],
            "창고관리자": ["창고관리", "재고관리"],
            "물류담당자": ["물류", "배송"],
            "설비담당자": ["설비운영", "설비관리"],
            "환경관리자": ["환경관리", "폐기물관리"],
            "기계조작원": ["기계조작", "장비운영"]
        }
        
        # 안전장비 종류 (8개)
        self.safety_equipment = [
            "안전모", "안전화", "안전고글", "안전복", "안전조끼", 
            "보호장갑", "마스크", "안전대"
        ]
        
        # 안전장비별 조사 매핑
        self.equipment_particles = {
            "안전모": {"을를": "를", "과와": "와"},
            "안전화": {"을를": "를", "과와": "와"},
            "안전고글": {"을를": "을", "과와": "과"},
            "안전복": {"을를": "을", "과와": "과"},
            "안전조끼": {"을를": "를", "과와": "와"},
            "보호장갑": {"을를": "을", "과와": "과"},
            "마스크": {"을를": "를", "과와": "와"},
            "안전대": {"을를": "를", "과와": "와"}
        }
        
        # 작업 타입별 조사 매핑
        self.work_particles = {
            "생산": "을", "제조": "를", "가공": "을", "조립": "을", "부품조립": "을",
            "포장": "을", "출하준비": "를", "검사": "를", "품질관리": "를", "라인작업": "을",
            "건설": "을", "시공": "을", "현장작업": "을", "설치": "를", "설계": "를",
            "토목": "을", "기초공사": "를", "용접": "을", "절단": "을", "재료절단": "을",
            "도장": "을", "표면처리": "를", "배관": "을", "설비설치": "를", "전기": "를",
            "전기설비": "를", "관리": "를", "감독": "을", "점검": "을", "상태점검": "을",
            "안전검사": "를", "안전관리": "를", "안전점검": "을", "현장관리": "를", "작업관리": "를",
            "운반": "을", "이송": "을", "청소": "를", "정리": "를", "정비": "를",
            "장비점검": "을", "보수": "를", "수리": "를", "유지보수": "를", "설비관리": "를",
            "창고관리": "를", "재고관리": "를", "물류": "를", "배송": "을", "설비운영": "을",
            "환경관리": "를", "폐기물관리": "를", "기계조작": "을", "장비운영": "을"
        }
        
        # 작업장 위치
        self.basic_locations = [
            "제조공장", "건설현장", "창고", "공장", "작업장", "정비소", "연구소",
            "실험실", "발전소", "정수장", "하수처리장", "소각장", "재활용센터"
        ]
        
        self.specific_locations = [
            "전자제품 제조공장", "자동차 부품 제조공장", "화학제품 제조공장",
            "식품 가공공장", "섬유 제조공장", "금속 가공공장", "기계 제조공장",
            "건설 현장", "도로 공사 현장", "아파트 건설 현장", "교량 건설 현장",
            "지하철 건설 현장", "터널 공사 현장", "항만 건설 현장", "발전소 건설 현장",
            "물류센터", "배송센터", "품질관리센터", "검사센터", "유지보수센터",
            "조선소", "항만", "석유화학단지", "철도 정비소", "도로 정비소",
            "통신시설", "전력시설", "가스시설", "상하수도시설", "환경시설"
        ]
        
        # 위험도 평가 (장비별)
        self.risk_assessment = {
            "high_risk": ["안전대", "안전모", "안전고글"],
            "medium_risk": ["안전화", "안전복", "안전조끼"],
            "low_risk": ["보호장갑", "마스크"]
        }
        
        # 시간 표현 (한글 70%, 숫자 30%)
        self.korean_time_expressions = [
            "아침", "오전", "점심시간", "오후", "저녁", "야간"
        ]
        
        # 다양한 기준 표현 (더 자연스럽고 현실적)
        self.standard_expressions = [
            "안전 기준", "기준값", "표준", "정상 기준", "허용 기준", "기본 기준",
            "안전 표준", "작업 기준", "관리 기준", "점검 기준", "운영 기준", "현장 기준"
        ]
        
        # 패턴 1: 시간 → 장소 → 직업 순서
        self.pattern1_structured = [
            "{time} {location} {job} {count}명 {missing_equip} 미착용 작업, {standard}",
            "{time} {location} {job} {count}명 {missing_equip} 없이 {work} 작업, {standard}",
            "{time} {location} {job} {count}명 {missing_equip} 미착용 상태, {standard}"
        ]
        
        self.pattern1_descriptive = [
            "{time} {location}에서 {job} {count}명이 {missing_equip_particle} 착용하지 않고 {work}하고 있습니다, {standard}",
            "{time} {location}에서 {job} {count}명이 {missing_equip} 미착용 상태로 작업하고 있습니다, {standard}",
            "{time} {location}에서 {job} {count}명이 {missing_equip} 없이 {work}하고 있습니다, {standard}"
        ]
        
        # 패턴 2: 장소 → 시간 → 직업 순서
        self.pattern2_structured = [
            "{location} {time} {job} {count}명 {missing_equip} 미착용 {work} 작업, {standard}",
            "{location} {time} {job} {count}명 {missing_equip} 미착용 상태, {standard}",
            "{location} {time} {job} {count}명 {missing_equip} 없이 작업, {standard}"
        ]
        
        self.pattern2_descriptive = [
            "{location}에서 {job} {count}명이 {time}에 {missing_equip} 미착용 상태로 {work}하고 있습니다, {standard}",
            "{location}에서 {job} {count}명이 {time}에 {missing_equip_particle} 착용하지 않고 작업하고 있습니다, {standard}",
            "{location}에서 {job} {count}명이 {time}에 {missing_equip} 없이 {work}하고 있습니다, {standard}"
        ]
        
        # 패턴 3: 직업 → 시간 → 장소 순서
        self.pattern3_structured = [
            "{job} {count}명 {time} {location} {missing_equip} 미착용 {work} 작업, {standard}",
            "{job} {count}명 {time} {location} {missing_equip} 착용없이 작업, {standard}",
            "{job} {count}명 {time} {location} {missing_equip} 미착용 상태, {standard}"
        ]
        
        self.pattern3_descriptive = [
            "{job} {count}명이 {time} {location}에서 {missing_equip} 미착용으로 {work}하고 있습니다, {standard}",
            "{job} {count}명이 {time} {location}에서 {missing_equip_particle} 착용하지 않고 작업하고 있습니다, {standard}",
            "{job} {count}명이 {time} {location}에서 {missing_equip} 없이 {work}하고 있습니다, {standard}"
        ]
        
        # 정상 상황 템플릿
        self.normal_pattern1 = [
            "{time} {location} {job} {count}명 안전장비 착용 {work} 작업, {standard}",
            "{time} {location} {job} {count}명 안전장비 완전착용 작업, {standard}",
            "{time} {location} {job} {count}명 안전장비 정상착용 상태, {standard}"
        ]
        
        self.normal_pattern2 = [
            "{location} {time} {job} {count}명 안전장비 착용 {work} 작업, {standard}",
            "{location} {time} {job} {count}명 안전장비 완전착용 작업, {standard}",
            "{location} {time} {job} {count}명 안전장비 정상착용 상태, {standard}"
        ]
        
        self.normal_pattern3 = [
            "{job} {count}명 {time} {location} 안전장비 착용 {work} 작업, {standard}",
            "{job} {count}명 {time} {location} 안전장비 완전착용 작업, {standard}",
            "{job} {count}명 {time} {location} 안전장비 정상착용 상태, {standard}"
        ]
        
        # 예측 상황 템플릿 (향후 시간대 예측)
        self.prediction_pattern1 = [
            "{future_time} {location}에서 {job} {count}명의 {work} 작업 시 안전장비 착용 위험도를 예측해주세요.",
            "{future_time} {location}에서 {job} {count}명의 {work} 작업 중 안전장비 미착용 가능성을 확인해주세요.",
            "{future_time} {location}에서 {job} {count}명의 {work} 작업 현장 안전상태를 예측 분석해주세요."
        ]
        
        self.prediction_pattern2 = [
            "{location}에서 {future_time} {job} {count}명의 {work} 작업 시 안전장비 착용 위험도를 예측해주세요.",
            "{location}에서 {future_time} {job} {count}명의 {work} 작업 중 안전장비 미착용 가능성을 확인해주세요.",
            "{location}에서 {future_time} {job} {count}명의 {work} 작업 현장 안전상태를 예측 분석해주세요."
        ]
        
        self.prediction_pattern3 = [
            "{job} {count}명의 {work} 작업 중 {future_time} {location}에서 안전장비 착용 위험도를 예측해주세요.",
            "{job} {count}명의 {work} 작업 시 {future_time} {location}에서 안전장비 미착용 가능성을 확인해주세요.",
            "{job} {count}명의 {work} 작업 현장 {future_time} {location}에서 안전상태를 예측 분석해주세요."
        ]
        
        # 미착용 표현 다양화 (자연스러운 조사 처리를 위해 수정)
        self.non_wearing_expressions = [
            "미착용", "착용 누락", "착용 소홀", "착용 위반",
            "착용 생략", "착용 방치", "착용 거부", "착용 태만"
        ]
        
        # 상황/상태 표현 다양화 (정상 상황용 - 긍정적 표현만)
        self.positive_situation_expressions = [
            "상황", "상태", "현상", "케이스"
        ]
        
        # 비정상 상황용 표현
        self.negative_situation_expressions = [
            "상황", "상태", "문제", "위반", "사안", "이슈", "현상", "케이스"
        ]
        
        # 관측 표현 (CCTV 기반 자연스러운 구어체)
        self.observation_expressions = [
            "확인되었습니다", "관찰되었습니다", "포착되었습니다", "발견되었습니다",
            "파악되었습니다", "목격되었습니다", "식별되었습니다", "인지되었습니다"
        ]
        
        # 위험도별 상황 분석 - 더 다양화
        self.high_risk_analysis = [
            "생명과 직결되는 심각한 안전 위험이 있습니다",
            "중대재해로 이어질 수 있는 고위험 상황입니다",
            "안전기준을 심각하게 위반한 상황입니다",
            "즉각적인 안전 조치가 필요한 긴급상황입니다",
            "심각한 안전사고 위험이 감지되고 있습니다",
            "생명 안전에 치명적인 위험이 예상됩니다",
            "중대한 산업재해 발생 가능성이 높습니다",
            "극도로 위험한 안전관리 실패 상황입니다"
        ]
        
        self.medium_risk_analysis = [
            "안전사고 발생 가능성이 높은 상황입니다",
            "부상 위험이 있는 안전 기준 미준수 상황입니다",
            "안전 관리 체계 강화가 필요한 상황입니다",
            "작업자 안전을 위한 개선이 요구되는 상황입니다",
            "중간 수준의 안전 위험이 확인되었습니다",
            "안전 규정 위반으로 인한 위험이 있습니다",
            "작업자 보호를 위한 조치가 시급합니다",
            "안전관리 소홀로 인한 리스크가 존재합니다"
        ]
        
        self.low_risk_analysis = [
            "안전 기준 준수를 위한 개선이 필요한 상황입니다",
            "지속적인 안전 관리가 요구되는 상황입니다",
            "안전 의식 강화가 필요한 상황입니다",
            "예방 차원의 안전 조치가 요구되는 상황입니다",
            "경미한 안전 규정 미준수가 발견되었습니다",
            "안전관리 개선을 통한 예방이 필요합니다",
            "작업 환경 안전성 향상이 요구됩니다",
            "기본적인 안전 수칙 준수가 필요한 상황입니다"
        ]
        
        # 위험도별 조치 요청 - CCTV 관제실 실무 메시지
        self.high_risk_actions = [
            "즉시 현장 관리자에게 연락하여 작업 중단을 지시해주세요",
            "해당 작업자들에게 즉시 안전장비 착용을 지도해주세요",
            "현장 안전담당자에게 알려서 긴급 조치를 취해주세요",
            "작업을 중단하고 안전장비 착용 후 재개하도록 연락해주세요",
            "현장 관리자에게 즉시 연락하여 안전장비 착용 상태를 확인해주세요",
            "해당 구역 책임자에게 알려서 안전점검을 실시해주세요",
            "현장 관리자에게 즉시 보고하고 안전조치를 취해주세요",
            "안전담당자에게 연락하여 즉시 현장 점검을 요청해주세요"
        ]
        
        self.medium_risk_actions = [
            "현장 관리자에게 연락하여 안전장비 착용을 지도해주세요",
            "해당 작업자들에게 안전장비 착용 상태를 확인해주세요",
            "현장 담당자에게 알려서 안전 관리를 강화해주세요",
            "안전담당자에게 연락하여 안전 점검을 실시해주세요",
            "현장 관리자에게 보고하여 작업자 안전교육을 실시해주세요",
            "해당 구역 관리자에게 연락하여 안전관리 감독을 강화해주세요",
            "현장 책임자에게 알려서 안전 규정 준수를 독려해주세요",
            "안전담당자에게 연락하여 현장 안전 점검을 요청해주세요"
        ]
        
        self.low_risk_actions = [
            "현장 담당자에게 연락하여 안전장비 착용 확인을 요청해주세요",
            "해당 작업자들에게 안전 기준 준수를 안내해주세요",
            "현장 관리자에게 알려서 안전 관리 점검을 요청해주세요",
            "안전담당자에게 연락하여 안전 감독을 강화해주세요",
            "현장 책임자에게 보고하여 정기적인 안전점검을 실시해주세요",
            "현장 관리자에게 연락하여 작업자 안전 교육을 실시해주세요",
            "안전담당자에게 알려서 예방적 안전관리를 강화해주세요",
            "해당 구역 관리자에게 연락하여 안전 수칙 준수를 안내해주세요"
        ]
        
        # 정상 상황 응답 - 더 다양화
        self.normal_responses = [
            "안전 기준을 잘 준수하고 있는 양호한 상태입니다",
            "작업장 안전이 적절히 관리되고 있습니다",
            "안전사고 예방이 효과적으로 이루어지고 있습니다",
            "현재 안전 상태가 만족스럽게 유지되고 있습니다",
            "안전장비 착용이 올바르게 이행되고 있습니다",
            "작업 현장의 안전관리가 원활히 진행되고 있습니다",
            "안전 수칙이 적절히 준수되어 안정적입니다",
            "현장 안전 체계가 효과적으로 작동하고 있습니다"
        ]
        
        self.normal_actions = [
            "현장 관리자에게 전달하여 지속적인 안전 관리를 당부해주세요",
            "해당 구역 담당자에게 알려서 현재 안전 상태를 유지해주세요",
            "현장 책임자에게 보고하여 안전 관리를 지속해주세요",
            "안전담당자에게 연락하여 현재 수준의 안전 관리를 유지해주세요",
            "현장 관리자에게 알려서 안전의식을 지속적으로 유지해주세요",
            "해당 구역 담당자에게 전달하여 우수한 안전관리를 계속해주세요",
            "현장 책임자에게 보고하여 안전 규정 준수를 지속해주세요",
            "안전담당자에게 연락하여 모범적인 안전관리 사례를 확산해주세요"
        ]
        
        # 미래 예측 분석 및 조치 - 더 다양화
        self.future_risk_analysis = [
            "향후 작업 강도 증가로 안전장비 이탈 위험이 예상됩니다",
            "장시간 작업 시 안전장비 착용 소홀 가능성이 우려됩니다",
            "작업 환경 변화로 안전장비 미착용 위험이 증가할 수 있습니다",
            "지속적인 작업으로 안전 의식 저하 위험이 예측됩니다",
            "작업 피로도 누적으로 안전 관리 소홀이 우려됩니다",
            "환경 변화에 따른 추가 안전 위험 요소가 발생할 수 있습니다",
            "장기간 반복 작업으로 인한 안전 의식 둔화가 예상됩니다",
            "작업량 증가로 인한 안전장비 착용 누락 가능성이 있습니다"
        ]
        
        self.future_actions = [
            "현장 관리자에게 연락하여 지속적인 안전 모니터링을 요청해주세요",
            "안전담당자에게 알려서 정기적인 안전 점검을 실시해주세요",
            "현장 책임자에게 보고하여 예방적 안전 관리를 강화해주세요",
            "해당 구역 관리자에게 연락하여 안전 교육 및 감독을 강화해주세요",
            "안전담당자에게 알려서 사전 예방적 안전관리를 실시해주세요",
            "현장 관리자에게 연락하여 지속적인 안전관리를 당부해주세요",
            "해당 구역 담당자에게 알려서 안전 의식 향상 교육을 실시해주세요",
            "현장 책임자에게 보고하여 예방 중심의 안전관리를 강화해주세요"
        ]
        
        # Output 패턴 (동적 조사 처리)
        self.output_pattern1 = [
            "{time}에 {location}에서 {job} {count}명의 {missing_str} {non_wearing} {situation}{situation_particle} {observation}.",
            "{time}에 {location}에서 {job} {count}명의 {missing_str} {non_wearing}{non_wearing_particle} {observation}."
        ]
        
        self.output_pattern2 = [
            "{location}에서 {time}에 {job} {count}명의 {missing_str} {non_wearing} {situation}{situation_particle} {observation}.",
            "{location}에서 {time}에 {job} {count}명의 {missing_str} {non_wearing}{non_wearing_particle} {observation}."
        ]
        
        self.output_pattern3 = [
            "{job} {count}명이 {time}에 {location}에서 {missing_str} {non_wearing} {situation}{situation_particle} {observation}.",
            "{job} {count}명이 {time}에 {location}에서 {missing_str} {non_wearing}{non_wearing_particle} {observation}."
        ]
        
        # 정상 상황 Output 패턴 (동적 조사 처리)
        self.normal_output_pattern1 = [
            "{time}에 {location}에서 {job} {count}명의 안전장비 착용 {situation}{situation_particle} {observation}.",
            "{time}에 {location}에서 {job} {count}명의 안전장비 완전착용{complete_particle} {observation}.",
            "{time}에 {location}에서 {job} {count}명의 안전장비 정상착용이 {observation}."
        ]
        
        self.normal_output_pattern2 = [
            "{location}에서 {time}에 {job} {count}명의 안전장비 착용 {situation}{situation_particle} {observation}.",
            "{location}에서 {time}에 {job} {count}명의 안전장비 완전착용{complete_particle} {observation}.",
            "{location}에서 {time}에 {job} {count}명의 안전장비 정상착용이 {observation}."
        ]
        
        self.normal_output_pattern3 = [
            "{job} {count}명이 {time}에 {location}에서 안전장비 착용 {situation}{situation_particle} {observation}.",
            "{job} {count}명이 {time}에 {location}에서 안전장비 완전착용{complete_particle} {observation}.",
            "{job} {count}명이 {time}에 {location}에서 안전장비 정상착용이 {observation}."
        ]
    
    def generate_time(self) -> str:
        """시간 생성 (한글 50%, 숫자 50%)"""
        if random.random() < 0.5:  # 한국형 시간 표현
            # 한국형 시간 표현 (구체적 시간 포함)
            time_type = random.choice(["아침", "오전", "점심시간", "오후", "저녁", "야간"])
            
            # 모든 시간에 분 포함
            minute_val = random.randint(1, 59)
            minute = f" {minute_val}분"
            
            if time_type == "오전":
                hour = random.randint(8, 11)
                return f"오전 {hour}시{minute}"
            elif time_type == "오후":
                hour = random.randint(1, 6)
                return f"오후 {hour}시{minute}"
            elif time_type == "아침":
                hour = random.randint(7, 9)
                return f"아침 {hour}시{minute}"
            elif time_type == "저녁":
                hour = random.randint(6, 8)
                return f"저녁 {hour}시{minute}"
            elif time_type == "점심시간":
                hour = random.randint(12, 13)
                return f"점심시간 {hour}시{minute}"
            else:  # 야간
                hour = random.randint(21, 23)
                return f"야간 {hour}시{minute}"
        else:
            # 24시간 형식 (더 다양한 시간대와 분)
            hour = random.randint(6, 23)
            minute = random.randint(0, 59)
            return f"{hour:02d}:{minute:02d}"
    
    def generate_future_time(self) -> str:
        """미래예측용 시간 생성 (향후 몇 시간 후 또는 내일까지)"""
        future_type = random.choice(["hours_later", "tomorrow"])
        
        if future_type == "hours_later":
            # 향후 몇 시간 후 (당일)
            hours_later = random.randint(2, 12)  # 2-12시간 후
            if random.random() < 0.7:  # 한국형 표현 비율 70%
                # 구체적 한글 시간 표현 (분 없이)
                current_hour = random.randint(8, 14)  # 현재 시간 가정
                future_hour = (current_hour + hours_later) % 24
                
                if future_hour < 12:
                    if future_hour >= 7 and future_hour <= 9:
                        return f"아침 {future_hour}시"
                    else:
                        return f"오전 {future_hour}시"
                elif future_hour == 12:
                    return f"점심시간 {future_hour}시"
                elif future_hour <= 18:
                    actual_hour = future_hour - 12 if future_hour > 12 else future_hour
                    return f"오후 {actual_hour}시"
                elif future_hour <= 20:
                    actual_hour = future_hour - 12
                    return f"저녁 {actual_hour}시"
                else:
                    return f"야간 {future_hour}시"
            else:
                # 24시간 형식 구체적 시간 표현 (분 없이)
                current_hour = random.randint(8, 14)  # 현재 시간 가정
                future_hour = (current_hour + hours_later) % 24
                return f"{future_hour:02d}:00"
        else:
            # 내일 구체적 시간 (분 없이)
            if random.random() < 0.7:  # 한국형 표현 70%
                hour = random.randint(7, 23)
                
                if hour < 12:
                    if hour >= 7 and hour <= 9:
                        return f"내일 아침 {hour}시"
                    else:
                        return f"내일 오전 {hour}시"
                elif hour == 12:
                    return f"내일 점심시간 {hour}시"
                elif hour <= 18:
                    actual_hour = hour - 12 if hour > 12 else hour
                    return f"내일 오후 {actual_hour}시"
                elif hour <= 20:
                    actual_hour = hour - 12
                    return f"내일 저녁 {actual_hour}시"
                else:
                    return f"내일 야간 {hour}시"
            else:
                # 24시간 형식
                hour = random.randint(7, 23)
                return f"내일 {hour:02d}:00"
    
    def generate_location(self) -> str:
        """작업장 위치 생성 (기본 50%, 구체적 50%)"""
        if random.random() < 0.5:
            return random.choice(self.basic_locations)
        else:
            return random.choice(self.specific_locations)
    
    def generate_job_work(self) -> Tuple[str, str]:
        """직업-작업 조합 생성"""
        job = random.choice(list(self.job_work_mapping.keys()))
        work = random.choice(self.job_work_mapping[job])
        return job, work
    
    def select_missing_equipment(self, count: int) -> List[str]:
        """미착용 안전장비 선택"""
        return random.sample(self.safety_equipment, min(count, len(self.safety_equipment)))
    
    def format_missing_equipment(self, missing_list: List[str]) -> str:
        """미착용 장비 포맷팅 (조사 포함)"""
        if len(missing_list) == 1:
            return missing_list[0]
        elif len(missing_list) == 2:
            first_particle = self.equipment_particles[missing_list[0]]["과와"]
            return f"{missing_list[0]}{first_particle} {missing_list[1]}"
        else:  # 3개 이상 - 올바른 조사 처리
            if len(missing_list) == 3:
                first = missing_list[0]
                second = missing_list[1]  
                third = missing_list[2]
                second_particle = self.equipment_particles[second]["과와"]
                return f"{first}, {second}{second_particle} {third}"
            else:  # 4개 이상
                result = ", ".join(missing_list[:-2])  # 마지막 2개 제외
                second_last = missing_list[-2]
                last = missing_list[-1]
                second_last_particle = self.equipment_particles[second_last]["과와"]
                return f"{result}, {second_last}{second_last_particle} {last}"
    
    def format_missing_equipment_with_particle(self, missing_list: List[str]) -> str:
        """미착용 장비 포맷팅 (을/를 조사 포함)"""
        if len(missing_list) == 1:
            particle = self.equipment_particles[missing_list[0]]["을를"]
            return f"{missing_list[0]}{particle}"
        elif len(missing_list) == 2:
            first_particle = self.equipment_particles[missing_list[0]]["과와"]
            last_particle = self.equipment_particles[missing_list[1]]["을를"]
            return f"{missing_list[0]}{first_particle} {missing_list[1]}{last_particle}"
        else:  # 3개 이상 - 올바른 조사 처리
            if len(missing_list) == 3:
                first = missing_list[0]
                second = missing_list[1]  
                third = missing_list[2]
                second_particle = self.equipment_particles[second]["과와"]
                third_particle = self.equipment_particles[third]["을를"]
                return f"{first}, {second}{second_particle} {third}{third_particle}"
            else:  # 4개 이상
                result = ", ".join(missing_list[:-2])  # 마지막 2개 제외
                second_last = missing_list[-2]
                last = missing_list[-1]
                second_last_particle = self.equipment_particles[second_last]["과와"]
                last_particle = self.equipment_particles[last]["을를"]
                return f"{result}, {second_last}{second_last_particle} {last}{last_particle}"
    
    def get_subject_particle(self, word: str) -> str:
        """주격 조사 선택 (이/가)"""
        if not word:
            return "이"
        
        last_char = word[-1]
        # 한글 유니코드 범위 확인
        if '가' <= last_char <= '힣':
            # 받침 확인: (문자 코드 - 가의 코드) % 28
            final_consonant = (ord(last_char) - ord('가')) % 28
            return "이" if final_consonant != 0 else "가"
        else:
            # 한글이 아닌 경우 기본값
            return "이"
    
    def get_object_particle(self, word: str) -> str:
        """목적격 조사 선택 (을/를)"""
        if not word:
            return "을"
        
        last_char = word[-1]
        # 한글 유니코드 범위 확인
        if '가' <= last_char <= '힣':
            # 받침 확인: (문자 코드 - 가의 코드) % 28
            final_consonant = (ord(last_char) - ord('가')) % 28
            return "을" if final_consonant != 0 else "를"
        else:
            # 한글이 아닌 경우 기본값
            return "을"
    
    def assess_risk_level(self, missing_equipment: List[str]) -> str:
        """위험도 평가"""
        high_risk_count = sum(1 for eq in missing_equipment if eq in self.risk_assessment["high_risk"])
        medium_risk_count = sum(1 for eq in missing_equipment if eq in self.risk_assessment["medium_risk"])
        low_risk_count = sum(1 for eq in missing_equipment if eq in self.risk_assessment["low_risk"])
        
        if high_risk_count > 0:
            return "high"
        elif medium_risk_count >= 2 or (medium_risk_count >= 1 and low_risk_count >= 1):
            return "medium"
        else:
            return "low"
    
    def get_sentence_structure(self, situation_type: str) -> int:
        """상황별 문장 구조 결정 (2문장 20%, 3문장 50%, 4문장 30%)"""
        return random.choices([2, 3, 4], weights=[20, 50, 30])[0]
    
    def generate_input(self, situation_type: str) -> Tuple[str, int]:
        """Input 생성"""
        time = self.generate_time()
        location = self.generate_location()
        job, work = self.generate_job_work()
        count = random.randint(1, 5)
        
        # 패턴 선택 (1, 2, 3 균등 분포)
        pattern_number = random.randint(1, 3)
        
        # 구조형 vs 설명형 (60:40)
        is_structured = random.random() < 0.6
        
        # 다양한 기준 표현 동적 선택
        standard = random.choice(self.standard_expressions)
        
        if situation_type == "정상":
            # 정상 상황 템플릿
            if pattern_number == 1:
                template = random.choice(self.normal_pattern1)
            elif pattern_number == 2:
                template = random.choice(self.normal_pattern2)
            else:
                template = random.choice(self.normal_pattern3)
            
            input_text = template.format(
                time=time, location=location, job=job, count=count, work=work, standard=standard
            )
        
        elif situation_type == "미래예측":
            # 미래예측 상황 템플릿 (향후 시간 사용)
            future_time = self.generate_future_time()
            
            if pattern_number == 1:
                template = random.choice(self.prediction_pattern1)
            elif pattern_number == 2:
                template = random.choice(self.prediction_pattern2)
            else:
                template = random.choice(self.prediction_pattern3)
            
            input_text = template.format(
                future_time=future_time, location=location, job=job, count=count, work=work
            )
        
        else:  # 비정상
            # 미착용 장비 선택
            equipment_count = random.randint(1, 3)
            missing_equipment = self.select_missing_equipment(equipment_count)
            missing_str = self.format_missing_equipment(missing_equipment)
            missing_str_with_particle = self.format_missing_equipment_with_particle(missing_equipment)
            
            # 비정상 상황 템플릿
            if pattern_number == 1:
                if is_structured:
                    template = random.choice(self.pattern1_structured)
                else:
                    template = random.choice(self.pattern1_descriptive)
            elif pattern_number == 2:
                if is_structured:
                    template = random.choice(self.pattern2_structured)
                else:
                    template = random.choice(self.pattern2_descriptive)
            else:
                if is_structured:
                    template = random.choice(self.pattern3_structured)
                else:
                    template = random.choice(self.pattern3_descriptive)
            
            input_text = template.format(
                time=time, location=location, job=job, count=count, work=work,
                missing_equip=missing_str, missing_equip_particle=missing_str_with_particle, standard=standard
            )
        
        return input_text, pattern_number
    
    def generate_output(self, input_text: str, situation_type: str, pattern_number: int) -> str:
        """Output 생성"""
        # Input에서 정보 추출 (구체적인 시간 표현 포함)
        time_match = re.search(r'(\d{2}:\d{2}|(?:아침|오전|점심시간|오후|저녁|야간)(?:\s+\d{1,2}시(?:\s+\d{1,2}분)?)?)', input_text)
        location_match = None
        job_match = None
        count_match = re.search(r'(\d+)명', input_text)
        
        # 장소 추출 (긴 장소명부터 먼저 매칭하여 구체적인 장소명 보존)
        all_locations = self.basic_locations + self.specific_locations
        all_locations_sorted = sorted(all_locations, key=len, reverse=True)
        for location in all_locations_sorted:
            if location in input_text:
                location_match = location
                break
        
        # 직업 추출 (전체 직업명을 정확히 매칭하여 축약 방지)
        all_jobs_sorted = sorted(self.job_work_mapping.keys(), key=len, reverse=True)
        for job in all_jobs_sorted:
            if job in input_text:
                job_match = job
                break
        
        # 기본값 설정
        time = time_match.group(1) if time_match else "오전"
        location = location_match if location_match else "작업장"
        job = job_match if job_match else "작업자"
        count = count_match.group(1) if count_match else "1"
        
        # 문장 구조 결정
        sentence_structure = self.get_sentence_structure(situation_type)
        
        # 관측 표현 선택
        observation = random.choice(self.observation_expressions)
        
        # 표현 다양화를 위한 변수 선택
        non_wearing = random.choice(self.non_wearing_expressions)
        
        # 상황별로 적절한 표현 선택
        if situation_type == "정상" or situation_type == "미래예측":
            situation = random.choice(self.positive_situation_expressions)
        else:
            situation = random.choice(self.negative_situation_expressions)
        
        # 동적 조사 처리
        situation_particle = self.get_subject_particle(situation)
        non_wearing_particle = self.get_subject_particle(non_wearing)
        complete_particle = self.get_subject_particle("완전착용")
        
        if situation_type == "정상":
            # 정상 상황 첫 문장
            if pattern_number == 1:
                first_sentence = random.choice(self.normal_output_pattern1).format(
                    time=time, location=location, job=job, count=count, 
                    situation=situation, situation_particle=situation_particle,
                    complete_particle=complete_particle, observation=observation
                )
            elif pattern_number == 2:
                first_sentence = random.choice(self.normal_output_pattern2).format(
                    time=time, location=location, job=job, count=count, 
                    situation=situation, situation_particle=situation_particle,
                    complete_particle=complete_particle, observation=observation
                )
            else:
                first_sentence = random.choice(self.normal_output_pattern3).format(
                    time=time, location=location, job=job, count=count, 
                    situation=situation, situation_particle=situation_particle,
                    complete_particle=complete_particle, observation=observation
                )
            
            # 정상 상황 응답
            response = random.choice(self.normal_responses)
            action = random.choice(self.normal_actions)
            
            if sentence_structure == 2:
                return f"{first_sentence} {action}."
            elif sentence_structure == 3:
                return f"{first_sentence} {response}. {action}."
            else:  # 4문장
                extra_info = "현재 상황을 지속적으로 모니터링하고 있습니다."
                return f"{first_sentence} {response}. {extra_info} {action}."
        
        elif situation_type == "미래예측":
            # 미래예측 상황 첫 문장
            if pattern_number == 1:
                first_sentence = random.choice(self.normal_output_pattern1).format(
                    time=time, location=location, job=job, count=count, 
                    situation=situation, situation_particle=situation_particle,
                    complete_particle=complete_particle, observation=observation
                )
            elif pattern_number == 2:
                first_sentence = random.choice(self.normal_output_pattern2).format(
                    time=time, location=location, job=job, count=count, 
                    situation=situation, situation_particle=situation_particle,
                    complete_particle=complete_particle, observation=observation
                )
            else:
                first_sentence = random.choice(self.normal_output_pattern3).format(
                    time=time, location=location, job=job, count=count, 
                    situation=situation, situation_particle=situation_particle,
                    complete_particle=complete_particle, observation=observation
                )
            
            # 미래예측 분석 및 조치
            analysis = random.choice(self.future_risk_analysis)
            action = random.choice(self.future_actions)
            
            if sentence_structure == 2:
                return f"{first_sentence} {action}."
            elif sentence_structure == 3:
                return f"{first_sentence} {analysis}. {action}."
            else:  # 4문장
                response = random.choice(self.normal_responses)
                return f"{first_sentence} {response}. {analysis}. {action}."
        
        else:  # 비정상
            # 미착용 장비 추출 (Input 순서 유지)
            missing_equipment = []
            
            # Input에서 장비가 나타나는 순서대로 추출
            equipment_positions = []
            for equipment in self.safety_equipment:
                pos = input_text.find(equipment)
                if pos != -1:
                    equipment_positions.append((pos, equipment))
            
            # 위치 순서로 정렬하여 Input 순서 유지
            equipment_positions.sort(key=lambda x: x[0])
            missing_equipment = [eq for pos, eq in equipment_positions]
            
            if not missing_equipment:
                missing_equipment = ["안전모"]  # 기본값
            
            missing_str = self.format_missing_equipment(missing_equipment)
            risk_level = self.assess_risk_level(missing_equipment)
            
            # 비정상 상황 첫 문장
            if pattern_number == 1:
                first_sentence = random.choice(self.output_pattern1).format(
                    time=time, location=location, job=job, count=count, 
                    missing_str=missing_str, non_wearing=non_wearing,
                    non_wearing_particle=non_wearing_particle,
                    situation=situation, situation_particle=situation_particle, 
                    observation=observation
                )
            elif pattern_number == 2:
                first_sentence = random.choice(self.output_pattern2).format(
                    time=time, location=location, job=job, count=count,
                    missing_str=missing_str, non_wearing=non_wearing,
                    non_wearing_particle=non_wearing_particle,
                    situation=situation, situation_particle=situation_particle, 
                    observation=observation
                )
            else:
                first_sentence = random.choice(self.output_pattern3).format(
                    time=time, location=location, job=job, count=count,
                    missing_str=missing_str, non_wearing=non_wearing,
                    non_wearing_particle=non_wearing_particle,
                    situation=situation, situation_particle=situation_particle, 
                    observation=observation
                )
            
            # 위험도별 분석 및 조치
            if risk_level == "high":
                analysis = random.choice(self.high_risk_analysis)
                action = random.choice(self.high_risk_actions)
            elif risk_level == "medium":
                analysis = random.choice(self.medium_risk_analysis)
                action = random.choice(self.medium_risk_actions)
            else:
                analysis = random.choice(self.low_risk_analysis)
                action = random.choice(self.low_risk_actions)
            
            if sentence_structure == 2:
                return f"{first_sentence} {action}."
            elif sentence_structure == 3:
                return f"{first_sentence} {analysis}. {action}."
            else:  # 4문장
                extra_safety_info = "현재 상황을 지속적으로 모니터링하고 있습니다."
                return f"{first_sentence} {analysis}. {extra_safety_info} {action}."
    
    def detect_pattern_from_text(self, text: str) -> int:
        """텍스트에서 패턴 감지"""
        # 시간 패턴
        time_patterns = [r'\d{2}:\d{2}', r'아침|오전|점심시간|오후|저녁|야간']
        
        # 장소 패턴
        all_locations = self.basic_locations + self.specific_locations
        
        # 직업 패턴
        all_jobs = list(self.job_work_mapping.keys())
        
        # 각 요소의 위치 찾기
        time_pos = None
        location_pos = None
        job_pos = None
        
        # 시간 위치 찾기
        for pattern in time_patterns:
            match = re.search(pattern, text)
            if match:
                time_pos = match.start()
                break
        
        # 장소 위치 찾기
        for location in all_locations:
            pos = text.find(location)
            if pos != -1:
                location_pos = pos
                break
        
        # 직업 위치 찾기
        for job in all_jobs:
            pos = text.find(job)
            if pos != -1:
                job_pos = pos
                break
        
        # 패턴 판단
        if time_pos is not None and location_pos is not None and job_pos is not None:
            if job_pos < time_pos < location_pos:
                return 3  # 직업 → 시간 → 장소
            elif time_pos < location_pos < job_pos:
                return 1  # 시간 → 장소 → 직업
            elif location_pos < time_pos < job_pos:
                return 2  # 장소 → 시간 → 직업
        elif time_pos is not None and location_pos is not None:
            if time_pos < location_pos:
                return 1  # 시간 → 장소
            else:
                return 2  # 장소 → 시간
        
        return 0  # 패턴 감지 실패
    
    def generate_dataset(self, size: int = 1000) -> List[Dict[str, str]]:
        """데이터셋 생성"""
        dataset = []
        
        # 상황별 비율 설정 (비정상 70%, 정상 10%, 미래예측 20%)
        abnormal_count = int(size * 0.70)  # 70%
        normal_count = int(size * 0.10)    # 10%
        future_count = int(size * 0.20)    # 20%
        
        # 총합이 정확히 맞도록 조정
        total_planned = abnormal_count + normal_count + future_count
        if total_planned != size:
            abnormal_count += (size - total_planned)
        
        # 비정상 상황 생성
        for _ in range(abnormal_count):
            input_text, pattern_number = self.generate_input("비정상")
            output_text = self.generate_output(input_text, "비정상", pattern_number)
            dataset.append({
                "Input": input_text,
                "Output": output_text,
                "Domain": self.domain
            })
        
        # 정상 상황 생성
        for _ in range(normal_count):
            input_text, pattern_number = self.generate_input("정상")
            output_text = self.generate_output(input_text, "정상", pattern_number)
            dataset.append({
                "Input": input_text,
                "Output": output_text,
                "Domain": self.domain
            })
        
        # 미래예측 상황 생성
        for _ in range(future_count):
            input_text, pattern_number = self.generate_input("미래예측")
            output_text = self.generate_output(input_text, "미래예측", pattern_number)
            dataset.append({
                "Input": input_text,
                "Output": output_text,
                "Domain": self.domain
            })
        
        # 데이터셋 섞기
        random.shuffle(dataset)
        
        return dataset

    def validate_dataset(self, dataset: List[Dict[str, str]]) -> Dict[str, float]:
        """데이터셋 품질 검증"""
        total_samples = len(dataset)
        
        # 문장 구조 비율 검증
        sentence_structure_counts = {2: 0, 3: 0, 4: 0, "other": 0}
        
        for item in dataset:
            sentences = [s.strip() for s in item["Output"].split('.') if s.strip()]
            sentence_count = len(sentences)
            
            if sentence_count in sentence_structure_counts:
                sentence_structure_counts[sentence_count] += 1
            else:
                sentence_structure_counts["other"] += 1
        
        # 상황 비율 검증 (Input 기준으로 정확한 분류)
        situation_counts = {"비정상": 0, "정상": 0, "미래예측": 0}
        
        # 미래예측 키워드 (Input에서 찾기)
        future_keywords = [
            "예측해주세요", "분석해주세요", "확인해주세요", "위험도를 예측", 
            "가능성을 확인", "안전상태를 예측", "미착용 가능성"
        ]
        
        # 정상 상황 키워드 (Input에서 찾기) 
        normal_keywords = [
            "안전장비 착용", "안전장비 완전착용", "안전장비 정상착용"
        ]
        
        # 비정상 상황 키워드 (Input에서 찾기)
        abnormal_keywords = [
            "미착용", "없이", "착용하지 않고", "착용없이"
        ]
        
        for item in dataset:
            input_text = item["Input"]
            
            # 미래예측 우선 확인
            is_future = any(keyword in input_text for keyword in future_keywords)
            if is_future:
                situation_counts["미래예측"] += 1
            else:
                # 정상/비정상 구분
                is_normal = any(keyword in input_text for keyword in normal_keywords)
                is_abnormal = any(keyword in input_text for keyword in abnormal_keywords)
                
                if is_normal and not is_abnormal:
                    situation_counts["정상"] += 1
                else:
                    situation_counts["비정상"] += 1
        
        # 패턴 일관성 검증
        pattern_counts = {1: 0, 2: 0, 3: 0, "inconsistent": 0, "undetected": 0}
        pattern_consistency_count = 0
        
        for item in dataset:
            input_pattern = self.detect_pattern_from_text(item["Input"])
            output_pattern = self.detect_pattern_from_text(item["Output"])
            
            if input_pattern == 0 or output_pattern == 0:
                pattern_counts["undetected"] += 1
            elif input_pattern == output_pattern:
                pattern_counts[input_pattern] += 1
                pattern_consistency_count += 1
            else:
                pattern_counts["inconsistent"] += 1
        
        # 비율 계산
        results = {
            "sentence_2_ratio": (sentence_structure_counts[2] / total_samples) * 100,
            "sentence_3_ratio": (sentence_structure_counts[3] / total_samples) * 100,
            "sentence_4_ratio": (sentence_structure_counts[4] / total_samples) * 100,
            "abnormal_ratio": (situation_counts["비정상"] / total_samples) * 100,
            "normal_ratio": (situation_counts["정상"] / total_samples) * 100,
            "future_ratio": (situation_counts["미래예측"] / total_samples) * 100,
            "pattern1_ratio": (pattern_counts[1] / total_samples) * 100,
            "pattern2_ratio": (pattern_counts[2] / total_samples) * 100,
            "pattern3_ratio": (pattern_counts[3] / total_samples) * 100,
            "pattern_consistency_ratio": (pattern_consistency_count / total_samples) * 100,
            "pattern_inconsistent_ratio": (pattern_counts["inconsistent"] / total_samples) * 100,
            "pattern_undetected_ratio": (pattern_counts["undetected"] / total_samples) * 100
        }
        
        return results
    
    def save_dataset(self, dataset: List[Dict[str, str]], filename: str):
        """데이터셋 저장"""
        directory = os.path.dirname(filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=["Input", "Output", "Domain"], quoting=csv.QUOTE_ALL)
            writer.writeheader()
            writer.writerows(dataset)
        
        print(f"✅ 데이터셋이 {filename}에 저장되었습니다.")
        print(f"   총 {len(dataset)}개의 데이터가 생성되었습니다.")

# 사용 예시
if __name__ == "__main__":
    # 생성기 초기화
    generator = Domain6GeneratorV10()
    
    # 1000개 데이터셋 생성
    dataset = generator.generate_dataset(1000)
    
    # 검증 수행
    validation_results = generator.validate_dataset(dataset)
    
    print("🔍 Domain 6 안전장비 미착용 감지 데이터셋 품질 검증 결과:")
    print(f"\n📝 문장 구조 비율:")
    print(f"   2문장 구조: {validation_results['sentence_2_ratio']:.1f}%")
    print(f"   3문장 구조: {validation_results['sentence_3_ratio']:.1f}%")
    print(f"   4문장 구조: {validation_results['sentence_4_ratio']:.1f}%")
    
    print(f"\n📊 상황 비율:")
    print(f"   비정상 상황: {validation_results['abnormal_ratio']:.1f}%")
    print(f"   정상 상황: {validation_results['normal_ratio']:.1f}%")
    print(f"   미래예측 상황: {validation_results['future_ratio']:.1f}%")
    
    print(f"\n🔄 패턴 일관성 검증:")
    print(f"   패턴 1 (시간→장소→직업): {validation_results['pattern1_ratio']:.1f}%")
    print(f"   패턴 2 (장소→시간→직업): {validation_results['pattern2_ratio']:.1f}%")
    print(f"   패턴 3 (직업→시간→장소): {validation_results['pattern3_ratio']:.1f}%")
    print(f"   패턴 일관성 비율: {validation_results['pattern_consistency_ratio']:.1f}%")
    print(f"   패턴 불일치 비율: {validation_results['pattern_inconsistent_ratio']:.1f}%")
    print(f"   패턴 미감지 비율: {validation_results['pattern_undetected_ratio']:.1f}%")
    
    # 데이터셋 저장
    output_file = "../domain6/domain6_dataset_1000.csv"
    generator.save_dataset(dataset, output_file)
    
    print("\n📊 생성된 데이터셋 샘플:")
    for i, item in enumerate(dataset[:5]):
        print(f"\n샘플 {i+1}:")
        print(f"Input: {item['Input']}")
        print(f"Output: {item['Output']}")
        print(f"Domain: {item['Domain']}")