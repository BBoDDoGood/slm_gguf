#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random
import csv
import os
import re
from typing import List, Dict, Tuple

class Domain8GeneratorV16:
    def __init__(self):
        self.domain = "히트맵 기반 체류 위험구간 분석"
        
        # 장소별 현실적인 기준 체류시간 (초 단위)
        self.place_baseline_times = {
            "쇼핑몰": 600, "백화점": 720, "마트": 300, "편의점": 120,
            "지하철역": 180, "버스정류장": 90, "공항": 1200, "기차역": 600,
            "도서관": 1800, "박물관": 900, "공원": 1200, "사무실": 480,
            "회의실": 900, "로비": 180, "복도": 120, "엘리베이터": 60,
            "강의실": 900, "식당": 600, "카페": 900, "체육관": 1200
        }
        
        # 기본 장소 (40%)
        self.basic_places = [
            "쇼핑몰", "백화점", "마트", "편의점", "지하철역", "버스정류장",
            "공항", "기차역", "도서관", "박물관", "공원", "사무실",
            "회의실", "로비", "복도", "엘리베이터", "강의실", "식당", "카페", "체육관"
        ]
        
        # 구체적 장소 (60%)
        self.specific_places = [
            "쇼핑몰 정문", "쇼핑몰 푸드코트", "쇼핑몰 주차장", "백화점 로비", "백화점 화장실", "백화점 엘리베이터",
            "마트 계산대", "마트 주차장", "마트 입구", "편의점 입구", "편의점 계산대", "지하철역 대합실",
            "지하철역 승강장", "지하철역 출입구", "버스정류장 대기실", "공항 출국장", "공항 수하물찾는곳", "공항 대기실",
            "기차역 대합실", "기차역 승강장", "기차역 매표소", "도서관 열람실", "도서관 출입구", "도서관 서고",
            "박물관 전시실", "박물관 로비", "박물관 카페", "공원 산책로", "공원 벤치", "공원 놀이터",
            "사무실 복도", "사무실 휴게실", "사무실 회의실", "회의실 A", "회의실 B", "회의실 입구",
            "로비 접수처", "로비 대기석", "로비 엘리베이터 앞", "복도 중간", "복도 끝", "엘리베이터 앞",
            "강의실 101호", "강의실 입구", "강의실 복도", "식당 테이블", "식당 주방", "식당 입구",
            "카페 테라스", "카페 입구", "카페 좌석", "체육관 농구장", "체육관 탈의실", "체육관 로비"
        ]
        
        # 인원 규모 설정
        self.person_counts = {
            "소규모": {"min": 1, "max": 8, "weight": 45},
            "중규모": {"min": 9, "max": 30, "weight": 35},
            "대규모": {"min": 31, "max": 150, "weight": 20}
        }
        
        # 밀도 범위 (명/㎡)
        self.density_ranges = {
            "저밀도": {"min": 0.1, "max": 1.2, "weight": 35},
            "중밀도": {"min": 1.2, "max": 3.5, "weight": 40},
            "고밀도": {"min": 3.5, "max": 8.0, "weight": 25}
        }
        
        # 패턴 1: 시간 → 장소 → 인원 순서 (40%)
        self.pattern1_structured = [
            "{time} {place} 인원 {count}명 밀도 {density}명/㎡ {duration}초간 체류, 기준 {baseline}초",
            "{time} {place} {count}명 밀도 {density}명/㎡ {duration}초간 대기, 안전기준 {baseline}초",
            "{time} {place} 인원밀도 {density}명/㎡ {count}명 {duration}초 정체, 허용기준 {baseline}초"
        ]
        
        self.pattern1_descriptive = [
            "{time} {place}에서 인원 {count}명이 밀도 {density}명/㎡로 {duration}초간 위치하고 있습니다, 정상기준 {baseline}초",
            "{time} {place}에서 {count}명이 밀도 {density}명/㎡ 상태로 {duration}초간 체류하고 있습니다, 표준기준 {baseline}초",
            "{time} {place}에서 인원밀도 {density}명/㎡로 {count}명이 {duration}초간 잔류하고 있습니다, 운영기준 {baseline}초"
        ]
        
        # 패턴 2: 장소 → 시간 → 인원 순서 (60%)
        self.pattern2_structured = [
            "{place} {time} 인원 {count}명 밀도 {density}명/㎡ {duration}초간 체류, 기준 {baseline}초",
            "{place} {time} {count}명 밀도 {density}명/㎡ {duration}초간 대기, 안전기준 {baseline}초",
            "{place} {time} 인원밀도 {density}명/㎡ {count}명 {duration}초 정체, 허용기준 {baseline}초"
        ]
        
        self.pattern2_descriptive = [
            "{place}에서 {time}에 인원 {count}명이 밀도 {density}명/㎡로 {duration}초간 위치하고 있습니다, 정상기준 {baseline}초",
            "{place}에서 {time}에 {count}명이 밀도 {density}명/㎡ 상태로 {duration}초간 체류하고 있습니다, 표준기준 {baseline}초",
            "{place}에서 {time}에 인원밀도 {density}명/㎡로 {count}명이 {duration}초간 잔류하고 있습니다, 운영기준 {baseline}초"
        ]
        
        # CCTV 기반 자연스러운 관측 동사 (대폭 다양화 - 20개 이상)
        self.observation_verbs = [
            "확인되었습니다", "관찰되었습니다", "포착되었습니다", "발견되었습니다",
            "파악되었습니다", "목격되었습니다", "식별되었습니다", "인지되었습니다",
            "감지되었습니다", "탐지되었습니다", "인식되었습니다", "확인되고 있습니다",
            "관측되었습니다", "검출되었습니다", "추적되었습니다", "발견되고 있습니다",
            "수집되었습니다", "기록되었습니다", "분석되었습니다", "모니터링되었습니다",
            "관리되고 있습니다", "점검되었습니다", "조사되었습니다", "관찰되고 있습니다"
        ]
        
        # 자연스러운 상황 표현 (대폭 다양화 - 20개 이상)
        self.natural_situation_templates = [
            "{count}명이 {duration}초간 대기하는 상황이",
            "{count}명이 {duration}초간 머무르는 현상이", 
            "{count}명의 {duration}초간 정체가",
            "{count}명이 {duration}초간 모여있는 상황이",
            "{count}명의 {duration}초간 체류가",
            "{count}명이 {duration}초간 잔류하는 모습이",
            "{count}명의 {duration}초간 대기가",
            "{count}명이 {duration}초간 집중된 상태가",
            "{count}명의 {duration}초간 집결이",
            "{count}명이 {duration}초간 위치한 현상이",
            "인원 {count}명의 {duration}초간 분포가",
            "{count}명이 {duration}초간 배치된 상황이",
            "{count}명의 {duration}초간 밀집이",
            "{count}명이 {duration}초간 점유한 상태가",
            "{count}명의 {duration}초간 형성이",
            "{count}명이 {duration}초간 유지되는 현상이",
            "{count}명의 {duration}초간 지속이",
            "{count}명이 {duration}초간 존재하는 상황이",
            "{count}명의 {duration}초간 활동이",
            "{count}명이 {duration}초간 응집된 모습이"
        ]
        
        # 정상 상황 응답 (다양화 - 15개 이상)
        self.normal_responses = [
            "정상기준 {baseline}초 내에서 안전한 상황으로 판단됩니다.",
            "허용기준 {baseline}초 범위 내의 일반적인 활동입니다.",
            "기준시간 {baseline}초를 준수하여 정상 운영 중입니다.",
            "안전기준 {baseline}초 내에서 원활히 진행되고 있습니다.",
            "표준기준 {baseline}초 범위의 정상적인 상황입니다.",
            "정상기준 {baseline}초 범위에서 안전하게 운영되고 있습니다.",
            "허용기준 {baseline}초 내에서 정상적으로 진행됩니다.",
            "기준시간 {baseline}초 범위의 일반적인 활동으로 확인됩니다.",
            "안전기준 {baseline}초 이하로 적정 수준을 유지하고 있습니다.",
            "표준기준 {baseline}초 내에서 정상 상태입니다.",
            "운영기준 {baseline}초 범위의 안정적인 상황입니다.",
            "기준치 {baseline}초를 충족하여 양호한 상태입니다.",
            "허용범위 {baseline}초 내에서 원활한 운영이 지속되고 있습니다.",
            "정상 수준 {baseline}초 이하로 문제없는 상황입니다.",
            "기준값 {baseline}초 내에서 적절히 관리되고 있습니다."
        ]
        
        # CCTV 관제실 정상상황 조치 (다양화 - 15개 이상)
        self.normal_actions = [
            "현장 담당자에게 알려서 현재 상태를 유지해주세요.",
            "해당 구역 관리자에게 연락하여 지속적인 관찰을 실시해주세요.",
            "현장 책임자에게 보고하여 안전 관리를 계속해주세요.",
            "관리팀에게 전달하여 정상 운영을 지속해주세요.",
            "현장 관리자에게 알려서 기본 보안 체계를 유지해주세요.",
            "담당 부서에 보고하여 현 상황을 지속 관리해주세요.",
            "관제센터에 알려서 정상 모니터링을 계속해주세요.",
            "현장 직원에게 연락하여 안정 상태를 유지해주세요.",
            "보안팀에게 전달하여 일반 경계를 지속해주세요.",
            "운영진에게 보고하여 표준 관리를 계속해주세요.",
            "관리 책임자에게 알려서 현재 수준을 유지해주세요.",
            "현장 관제실에 연락하여 정상 운영을 지속해주세요.",
            "해당 팀장에게 보고하여 기본 관찰을 계속해주세요.",
            "운영 관리자에게 알려서 안전 상태를 유지해주세요.",
            "관련 부서에 전달하여 표준 프로토콜을 지속해주세요."
        ]
        
        # 경미한 초과 응답 (차이값 포함, 자연스럽게 수정)
        self.minor_excess_responses = [
            "기준시간 {baseline}초를 {excess}초 초과하여 경미한 주의가 요구됩니다.",
            "안전기준 {baseline}초보다 {excess}초 더 지연되어 주의가 필요합니다.",
            "허용시간 {baseline}초를 {excess}초 넘어서 관찰 강화가 요구됩니다.",
            "정상기준 {baseline}초를 {excess}초 초과하여 작은 차이가 발생했습니다."
        ]
        
        # CCTV 관제실 경미한 초과 조치 (다양화)
        self.minor_excess_actions = [
            "현장 담당자에게 연락하여 상황 점검을 요청해주세요.",
            "해당 구역 관리자에게 알려서 관찰을 강화해주세요.",
            "현장 책임자에게 보고하여 추가 확인을 실시해주세요.",
            "관리팀에게 전달하여 현장 모니터링을 강화해주세요."
        ]
        
        # 중간 초과 응답 (차이값 포함, 다양화)
        self.moderate_excess_responses = [
            "기준시간 {baseline}초를 {excess}초 초과하여 경계 태세가 요구됩니다.",
            "안전기준 {baseline}초보다 {excess}초 더 지연되어 경계 상황입니다.",
            "허용시간 {baseline}초를 {excess}초 넘어서 주의 경보가 발령되었습니다.",
            "정상기준 {baseline}초를 {excess}초 초과하여 경계 강화가 요구됩니다."
        ]
        
        # CCTV 관제실 중간 초과 조치 (다양화)
        self.moderate_excess_actions = [
            "현장 담당자에게 연락하여 즉시 현장 확인을 요청해주세요.",
            "해당 구역 책임자에게 알려서 출입 관리를 강화해주세요.",
            "현장 관리자에게 보고하여 보안 점검을 실시해주세요.",
            "경비팀에게 연락하여 현장 순찰을 강화해주세요."
        ]
        
        # 심각한 초과 응답 (차이값 포함, 다양화)
        self.severe_excess_responses = [
            "기준시간 {baseline}초를 {excess}초나 초과하여 위험 상황으로 판단됩니다.",
            "안전기준 {baseline}초보다 {excess}초나 더 지연되어 심각한 상황입니다.",
            "허용시간 {baseline}초를 {excess}초나 넘어서 긴급 대응이 요구됩니다.",
            "정상기준 {baseline}초를 {excess}초나 초과하여 경고 단계로 상향되었습니다."
        ]
        
        # CCTV 관제실 심각한 초과 조치 (다양화 - 20개 이상)
        self.severe_excess_actions = [
            "현장 관리자에게 즉시 연락하여 긴급 조치를 취해주세요.",
            "담당팀에게 연락하여 즉시 현장 출동을 요청해주세요.",
            "해당 구역 책임자에게 알려서 보안 시스템을 점검해주세요.",
            "경비팀에게 즉시 연락하여 현장 통제를 실시해주세요.",
            "관제센터에 보고하여 상황 관리를 강화해주세요.",
            "응급대응팀에게 연락하여 즉시 대응을 요청해주세요.",
            "현장 지휘관에게 알려서 긴급 상황 관리를 실시해주세요.",
            "보안 책임자에게 즉시 보고하여 비상 조치를 취해주세요.",
            "관리 본부에 연락하여 긴급 대응을 요청해주세요.",
            "현장 관제팀에게 알려서 즉시 상황 통제를 실시해주세요.",
            "위험 관리팀에게 연락하여 긴급 프로토콜을 가동해주세요.",
            "현장 안전팀에게 즉시 보고하여 대응 조치를 취해주세요.",
            "관리 센터에 연락하여 즉시 상황 분석을 요청해주세요.",
            "비상 대응팀에게 알려서 긴급 출동을 요청해주세요.",
            "현장 운영진에게 즉시 연락하여 위험 관리를 실시해주세요.",
            "안전 관리팀에게 보고하여 즉시 대응 체계를 가동해주세요.",
            "현장 총괄팀에게 연락하여 긴급 상황 대응을 요청해주세요.",
            "관제 본부에 즉시 보고하여 비상 관리를 실시해주세요.",
            "현장 지원팀에게 알려서 즉시 안전 조치를 취해주세요.",
            "위기 관리팀에게 연락하여 긴급 대응을 요청해주세요."
        ]
        
        # 미래예측 조치 (다양화 - 15개 이상)
        self.prediction_actions = [
            "현장 담당자에게 연락하여 사전에 경비팀을 배치해주세요.",
            "해당 구역 관리자에게 알려서 예방 조치를 실시해주세요.",
            "현장 책임자에게 보고하여 안내 시스템을 점검해주세요.",
            "관리팀에게 전달하여 추가 인력 배치를 검토해주세요.",
            "경비팀에게 연락하여 사전 순찰을 강화해주세요.",
            "운영팀에게 알려서 예방적 관리를 실시해주세요.",
            "관제센터에 보고하여 사전 모니터링을 강화해주세요.",
            "현장 관리진에게 연락하여 예측 대응을 준비해주세요.",
            "보안팀에게 전달하여 사전 경계를 강화해주세요.",
            "관리 본부에 알려서 예방 체계를 점검해주세요.",
            "현장 지원팀에게 연락하여 사전 준비를 실시해주세요.",
            "운영 관리자에게 보고하여 예방 조치를 검토해주세요.",
            "안전팀에게 전달하여 사전 대응 계획을 수립해주세요.",
            "관제팀에게 알려서 예측 모니터링을 실시해주세요.",
            "현장 운영진에게 연락하여 사전 관리를 강화해주세요."
        ]

    def generate_dynamic_time(self) -> Tuple[str, int]:
        """동적 시간 생성 (하드코딩 없이)"""
        if random.random() < 0.6:
            hour = random.randint(0, 23)
            minute = random.randint(0, 59)
            time_str = f"{hour:02d}:{minute:02d}"
            time_hour = hour
        else:
            is_morning = random.random() < 0.5
            hour = random.randint(1, 12)
            minute = random.randint(0, 59)
            
            if is_morning:
                time_str = f"오전 {hour}시 {minute}분"
                time_hour = hour
            else:
                time_str = f"오후 {hour}시 {minute}분" 
                time_hour = hour + 12 if hour != 12 else 12
        
        return time_str, time_hour

    def generate_future_prediction(self, current_hour: int, current_count: int) -> str:
        """현실적인 미래예측 생성"""
        if random.random() < 0.5:
            future_hour = min(current_hour + random.randint(2, 8), 23)
            if future_hour < 12:
                future_time = f"오전 {future_hour}시"
            elif future_hour == 12:
                future_time = "오후 12시"
            else:
                future_time = f"오후 {future_hour-12}시"
            day_prefix = "오늘"
        else:
            future_hour = random.randint(8, 22)
            if future_hour < 12:
                future_time = f"오전 {future_hour}시"
            elif future_hour == 12:
                future_time = "오후 12시"
            else:
                future_time = f"오후 {future_hour-12}시"
            day_prefix = "내일"
        
        predicted_count = int(current_count * random.uniform(1.2, 2.8))
        
        return f"{day_prefix} {future_time}에는 약 {predicted_count}명의 유사한 상황이 예상되어 주의가 요구됩니다."

    def generate_person_count(self) -> int:
        """인원 수 생성"""
        scale = random.choices(
            list(self.person_counts.keys()),
            weights=[self.person_counts[s]["weight"] for s in self.person_counts.keys()]
        )[0]
        return random.randint(
            self.person_counts[scale]["min"],
            self.person_counts[scale]["max"]
        )

    def generate_density(self) -> float:
        """밀도 생성"""
        density_type = random.choices(
            list(self.density_ranges.keys()),
            weights=[self.density_ranges[d]["weight"] for d in self.density_ranges.keys()]
        )[0]
        return round(random.uniform(
            self.density_ranges[density_type]["min"],
            self.density_ranges[density_type]["max"]
        ), 1)

    def generate_place(self) -> str:
        """장소 생성"""
        if random.random() < 0.4:
            return random.choice(self.basic_places)
        else:
            return random.choice(self.specific_places)

    def generate_stay_time_and_baseline(self, place: str, situation_type: str) -> Tuple[int, int]:
        """체류시간과 기준시간 생성 - 상황에 따른 조정"""
        base_place = place.split()[0] if " " in place else place
        
        if base_place in self.place_baseline_times:
            baseline = self.place_baseline_times[base_place]
        else:
            baseline = 600
        
        # 상황에 따른 체류시간 생성
        if situation_type == "정상":
            # 정상: 기준시간 이하
            min_time = int(baseline * 0.3)
            max_time = baseline
            duration = random.randint(min_time, max_time)
        elif situation_type == "미래예측":
            # 미래예측: 다양한 범위
            min_time = int(baseline * 0.5)
            max_time = int(baseline * 2.5)
            duration = random.randint(min_time, max_time)
        else:
            # 비정상: 기준시간 초과
            min_time = baseline + 1
            max_time = int(baseline * 3.0)
            duration = random.randint(min_time, max_time)
        
        return duration, baseline

    def get_sentence_structure(self, situation_type: str) -> int:
        """문장 구조 결정 - 더 다양한 구조"""
        if situation_type == "미래예측":
            return random.choices([2, 3, 4], weights=[20, 40, 40])[0]
        elif situation_type == "정상":
            return random.choices([1, 2, 3], weights=[30, 50, 20])[0]
        else:  # 비정상
            return random.choices([2, 3, 4, 5], weights=[15, 35, 35, 15])[0]

    def choose_situation(self) -> str:
        """상황 선택 - 정상 10%, 비정상 70%, 미래예측 20%"""
        rand = random.random()
        if rand < 0.1:
            return "정상"
        elif rand < 0.8:
            return "비정상" 
        else:
            return "미래예측"

    def generate_input(self, pattern: str, structure_type: str, data: Dict) -> str:
        """Input 생성"""
        if pattern == "시간":
            pattern_num = "1"
        else:
            pattern_num = "2"
            
        if structure_type == "구조형":
            templates = getattr(self, f"pattern{pattern_num}_structured")
        else:
            templates = getattr(self, f"pattern{pattern_num}_descriptive")
            
        template = random.choice(templates)
        
        return template.format(
            time=data["time"],
            place=data["place"],
            count=data["count"],
            density=data["density"],
            duration=data["duration"],
            baseline=data["baseline"]
        )

    def generate_output(self, input_text: str, situation_type: str, pattern_number: int, data: Dict) -> str:
        """Output 생성 - 다양한 구조 패턴으로 고착화 해결"""
        
        verb = random.choice(self.observation_verbs)
        
        # 다양한 첫 문장 구조 패턴 (5가지)
        structure_type = random.randint(1, 5)
        
        if structure_type == 1:
            # 표준형: 시간-장소-상세정보
            if pattern_number == 1:
                first_sentence = f"{data['time']}에 {data['place']}에서 인원 {data['count']}명이 밀도 {data['density']}명/㎡로 {data['duration']}초간 대기하는 상황이 {verb}"
            else:
                first_sentence = f"{data['place']}에서 {data['time']}에 인원 {data['count']}명이 밀도 {data['density']}명/㎡로 {data['duration']}초간 대기하는 상황이 {verb}"
        elif structure_type == 2:
            # 간략형: 핵심 정보 중심
            situation_template = random.choice(self.natural_situation_templates)
            situation_expr = situation_template.format(count=data["count"], duration=data["duration"])
            if pattern_number == 1:
                first_sentence = f"{data['time']}에 {data['place']}에서 {situation_expr} {verb}"
            else:
                first_sentence = f"{data['place']}에서 {data['time']}에 {situation_expr} {verb}"
        elif structure_type == 3:
            # 밀도 중심형: 밀도 정보 강조
            if pattern_number == 1:
                first_sentence = f"{data['time']} {data['place']} 구역에서 밀도 {data['density']}명/㎡로 {data['count']}명이 {data['duration']}초간 집중된 현상이 {verb}"
            else:
                first_sentence = f"{data['place']} 구역에서 {data['time']}에 밀도 {data['density']}명/㎡로 {data['count']}명이 {data['duration']}초간 집중된 현상이 {verb}"
        elif structure_type == 4:
            # 시간 중심형: 체류시간 강조
            if pattern_number == 1:
                first_sentence = f"{data['time']}에 {data['place']}에서 {data['duration']}초간 {data['count']}명의 체류가 밀도 {data['density']}명/㎡로 {verb}"
            else:
                first_sentence = f"{data['place']}에서 {data['time']}에 {data['duration']}초간 {data['count']}명의 체류가 밀도 {data['density']}명/㎡로 {verb}"
        else:  # structure_type == 5
            # 인원 중심형: 인원수 강조
            if pattern_number == 1:
                first_sentence = f"{data['time']}에 {data['place']}에서 총 {data['count']}명이 밀도 {data['density']}명/㎡ 수준으로 {data['duration']}초간 위치한 상태가 {verb}"
            else:
                first_sentence = f"{data['place']}에서 {data['time']}에 총 {data['count']}명이 밀도 {data['density']}명/㎡ 수준으로 {data['duration']}초간 위치한 상태가 {verb}"
        
        # 차이값 계산
        baseline = data["baseline"]
        duration = data["duration"]
        excess = duration - baseline
        
        # 실제 상황 판단 - situation_type을 우선 고려
        if situation_type == "미래예측":
            actual_situation = "미래예측"
        elif situation_type == "정상" or duration <= baseline:
            actual_situation = "정상"
        elif excess <= 30:
            actual_situation = "경미한 초과"
        elif excess <= 100:
            actual_situation = "중간 초과"
        else:
            actual_situation = "심각한 초과"
        
        sentence_structure = self.get_sentence_structure(actual_situation)
        
        # 문장 배치 순서 다양화 (3가지 패턴)
        order_type = random.randint(1, 3)
        
        # 상황별 응답 생성 (다양한 순서와 구조)
        if actual_situation == "정상":
            response = random.choice(self.normal_responses).format(baseline=baseline)
            action = random.choice(self.normal_actions)
            
            if sentence_structure == 1:
                return f"{first_sentence}. {response}"
            elif sentence_structure == 2:
                if order_type == 1:
                    return f"{first_sentence}. {response}"
                else:
                    return f"{first_sentence}. {action}"
            else:  # 3
                if order_type == 1:
                    return f"{first_sentence}. {response} {action}"
                elif order_type == 2:
                    return f"{response} {first_sentence}. {action}"
                else:
                    return f"{first_sentence}. {action} {response}"
                
        elif actual_situation == "미래예측":
            prediction = self.generate_future_prediction(data["time_hour"], data["count"])
            action = random.choice(self.prediction_actions)
            
            if sentence_structure == 2:
                if order_type == 1:
                    return f"{first_sentence}. {action}"
                else:
                    return f"{first_sentence}. {prediction}"
            elif sentence_structure == 3:
                if order_type == 1:
                    return f"{first_sentence}. {prediction} {action}"
                elif order_type == 2:
                    return f"{prediction} {first_sentence}. {action}"
                else:
                    return f"{first_sentence}. {action} {prediction}"
            else:  # 4
                extra_action = random.choice([a for a in self.prediction_actions if a != action])
                if order_type == 1:
                    return f"{first_sentence}. {prediction} {action} {extra_action}"
                elif order_type == 2:
                    return f"{prediction} {first_sentence}. {action} {extra_action}"
                else:
                    return f"{first_sentence}. {action} {prediction} {extra_action}"
                
        elif actual_situation == "경미한 초과":
            response = random.choice(self.minor_excess_responses).format(baseline=baseline, excess=excess)
            action = random.choice(self.minor_excess_actions)
            
            if sentence_structure == 2:
                if order_type == 1:
                    return f"{first_sentence}. {action}"
                else:
                    return f"{first_sentence}. {response}"
            elif sentence_structure == 3:
                if order_type == 1:
                    return f"{first_sentence}. {response} {action}"
                elif order_type == 2:
                    return f"{response} {first_sentence}. {action}"
                else:
                    return f"{first_sentence}. {action} {response}"
            elif sentence_structure == 4:
                extra_info = "경미한 주의 관찰이 요구되는 상황입니다."
                if order_type == 1:
                    return f"{first_sentence}. {response} {extra_info} {action}"
                elif order_type == 2:
                    return f"{first_sentence}. {extra_info} {response} {action}"
                else:
                    return f"{response} {first_sentence}. {extra_info} {action}"
            else:  # 5
                extra_info = "경미한 주의 관찰이 요구되는 상황입니다."
                extra_action = random.choice([a for a in self.minor_excess_actions if a != action])
                return f"{first_sentence}. {response} {extra_info} {action} {extra_action}"
                
        elif actual_situation == "중간 초과":
            response = random.choice(self.moderate_excess_responses).format(baseline=baseline, excess=excess)
            action = random.choice(self.moderate_excess_actions)
            
            if sentence_structure == 2:
                if order_type == 1:
                    return f"{first_sentence}. {action}"
                else:
                    return f"{response} {first_sentence}. {action}"
            elif sentence_structure == 3:
                if order_type == 1:
                    return f"{first_sentence}. {response} {action}"
                elif order_type == 2:
                    return f"{response} {first_sentence}. {action}"
                else:
                    return f"{first_sentence}. {action} {response}"
            elif sentence_structure == 4:
                extra_info = "경계 태세 강화가 요구되는 상황입니다."
                if order_type == 1:
                    return f"{first_sentence}. {response} {extra_info} {action}"
                elif order_type == 2:
                    return f"{first_sentence}. {extra_info} {response} {action}"
                else:
                    return f"{response} {first_sentence}. {extra_info} {action}"
            else:  # 5
                extra_info = "경계 태세 강화가 요구되는 상황입니다."
                extra_action = random.choice([a for a in self.moderate_excess_actions if a != action])
                return f"{first_sentence}. {response} {extra_info} {action} {extra_action}"
                
        else:  # 심각한 초과
            response = random.choice(self.severe_excess_responses).format(baseline=baseline, excess=excess)
            action = random.choice(self.severe_excess_actions)
            
            if sentence_structure == 2:
                if order_type == 1:
                    return f"{first_sentence}. {action}"
                else:
                    return f"{response} {first_sentence}. {action}"
            elif sentence_structure == 3:
                if order_type == 1:
                    return f"{first_sentence}. {response} {action}"
                elif order_type == 2:
                    return f"{response} {first_sentence}. {action}"
                else:
                    return f"{first_sentence}. {action} {response}"
            elif sentence_structure == 4:
                extra_info = "위험 요소가 감지된 긴급 상황입니다."
                if order_type == 1:
                    return f"{first_sentence}. {response} {extra_info} {action}"
                elif order_type == 2:
                    return f"{first_sentence}. {extra_info} {response} {action}"
                else:
                    return f"{response} {first_sentence}. {extra_info} {action}"
            else:  # 5
                extra_info = "위험 요소가 감지된 긴급 상황입니다."
                extra_action = random.choice([a for a in self.severe_excess_actions if a != action])
                return f"{first_sentence}. {response} {extra_info} {action} {extra_action}"

    def detect_pattern_from_text(self, text: str) -> int:
        """텍스트에서 패턴 감지"""
        if re.match(r'^(\d{2}:\d{2}|오전|오후|새벽|아침|낮|저녁)', text):
            return 1
        else:
            return 2

    def generate_dataset(self, size: int = 1000) -> List[Dict[str, str]]:
        """데이터셋 생성 - 확장 가능한 비율 시스템"""
        dataset = []
        
        # 백분율 기반 비율 계산 (확장 가능)
        normal_count = int(size * 0.10)  # 10%
        prediction_count = int(size * 0.20)  # 20%
        abnormal_count = size - normal_count - prediction_count  # 나머지 70%
        
        situations = ["정상"] * normal_count + ["비정상"] * abnormal_count + ["미래예측"] * prediction_count
        random.shuffle(situations)
        
        for i in range(size):
            pattern = "시간" if random.random() < 0.4 else "장소"
            structure_type = "구조형" if random.random() < 0.6 else "설명형"
            situation = situations[i]  # 미리 정해진 상황 사용
            
            time_str, time_hour = self.generate_dynamic_time()
            place = self.generate_place()
            count = self.generate_person_count()
            density = self.generate_density()
            duration, baseline = self.generate_stay_time_and_baseline(place, situation)
            
            data = {
                "time": time_str,
                "time_hour": time_hour,
                "place": place,
                "count": count,
                "density": density,
                "duration": duration,
                "baseline": baseline
            }
            
            input_text = self.generate_input(pattern, structure_type, data)
            pattern_number = self.detect_pattern_from_text(input_text)
            output_text = self.generate_output(input_text, situation, pattern_number, data)
            
            dataset.append({
                "Input": input_text,
                "Output": output_text,
                "Domain": self.domain
            })
        
        return dataset

    def save_dataset(self, dataset: List[Dict[str, str]], filename: str):
        """데이터셋 저장 (정확한 경로)"""
        # 현재 working directory 기준으로 상대 경로 생성
        if not filename.startswith('/'):
            # common 폴더에서 실행되므로 ../.. 를 사용하여 프로젝트 루트로 이동
            output_path = os.path.join("..", "..", filename)
        else:
            output_path = filename
            
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['Input', 'Output', 'Domain'], quoting=csv.QUOTE_ALL)
            writer.writeheader()
            writer.writerows(dataset)
        
        print(f"데이터셋이 {output_path}에 저장되었습니다.")

    def validate_dataset(self, dataset: List[Dict[str, str]]) -> Dict[str, float]:
        """데이터셋 검증 - 논리적 일치성 강화"""
        total = len(dataset)
        
        # 대화형 표현 검증 (더 다양한 패턴 포함)
        conversational_count = sum(1 for item in dataset 
                                 if any(phrase in item["Output"] for phrase in 
                                       ["해주세요", "바랍니다", "해주시기", "연락해주", "점검해주", "확인해주", 
                                        "알려서", "전달하여", "보고하여", "요청해주", "실시해주", "취해주"]))
        
        # 마침표 오류 검증
        punctuation_errors = sum(1 for item in dataset 
                               if not item["Output"].strip().endswith('.'))
        
        # 부자연스러운 표현 검증
        unnatural_count = sum(1 for item in dataset 
                            if any(phrase in item["Output"] for phrase in 
                                  ["집중이 탐지", "체류하는 상황이", "머물러 있는", "집중이 확인", "몰림이 감지"]))
        
        # Input-Output 정보 일치성 검증 (강화)
        consistent_count = 0
        for item in dataset:
            input_text = item["Input"]
            output_text = item["Output"]
            
            # 인원수 확인
            count_match = False
            input_count = re.search(r'(\d+)명', input_text)
            if input_count:
                count_num = input_count.group(1)
                if f"{count_num}명이" in output_text or f"인원 {count_num}명" in output_text or f"{count_num}명의" in output_text:
                    count_match = True
            
            # 밀도 확인
            density_match = False
            input_density = re.search(r'밀도 ([\d.]+)명/㎡', input_text)
            if input_density:
                density_num = input_density.group(1)
                if f"밀도 {density_num}명/㎡" in output_text or f"인원밀도 {density_num}명/㎡" in output_text:
                    density_match = True
            
            # 체류시간 확인
            duration_match = False
            input_duration = re.search(r'(\d+)초간', input_text)
            if input_duration:
                duration_num = input_duration.group(1)
                if f"{duration_num}초간" in output_text:
                    duration_match = True
            
            # 기준값 확인
            baseline_match = False
            baseline_in_input = re.search(r'기준 (\d+)초|안전기준 (\d+)초|허용기준 (\d+)초|정상기준 (\d+)초|표준기준 (\d+)초|운영기준 (\d+)초', input_text)
            if baseline_in_input:
                baseline_num = [g for g in baseline_in_input.groups() if g][0]
                if f"{baseline_num}초" in output_text:
                    baseline_match = True
            
            # 시간 확인
            time_match = False
            if re.search(r'\d{2}:\d{2}', input_text):
                time_in_input = re.search(r'\d{2}:\d{2}', input_text).group()
                if time_in_input in output_text:
                    time_match = True
            elif '오전' in input_text or '오후' in input_text:
                if ('오전' in output_text and '오전' in input_text) or ('오후' in output_text and '오후' in input_text):
                    time_match = True
            
            # 장소 확인
            place_match = False
            # Input에서 첫 번째 단어나 장소명 추출
            input_parts = input_text.split()
            for part in input_parts[:3]:  # 처음 3개 단어에서 장소 찾기
                if part in output_text and len(part) > 2:  # 2글자 이상인 경우만
                    place_match = True
                    break
            
            # 모든 요소가 일치하는 경우만 논리적 일치로 판단
            if count_match and density_match and duration_match and baseline_match and time_match and place_match:
                consistent_count += 1
        
        return {
            "총 개수": total,
            "대화형 표현 비율": f"{conversational_count/total*100:.1f}%",
            "마침표 오류": punctuation_errors,
            "부자연스러운 표현": unnatural_count,
            "논리적 일치성": f"{consistent_count/total*100:.1f}%"
        }

def main():
    """메인 실행 함수"""
    generator = Domain8GeneratorV16()
    
    print("도메인8 히트맵 기반 체류 위험구간 분석 데이터셋 생성 중...")
    dataset = generator.generate_dataset(1000)
    
    # 결과 저장 (정확한 경로)
    output_path = "dataset/domain8/domain8_dataset_1000.csv"
    generator.save_dataset(dataset, output_path)
    
    # 검증 결과 출력
    validation = generator.validate_dataset(dataset)
    print("\n=== 데이터셋 검증 결과 ===")
    for key, value in validation.items():
        print(f"{key}: {value}")
    
    print(f"\n데이터셋 생성 완료: {output_path}")

if __name__ == "__main__":
    main()