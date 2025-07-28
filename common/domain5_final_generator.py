#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random
import csv
import os
import re
import datetime
from typing import List, Dict, Tuple

class Domain5GeneratorV10:
    def __init__(self):
        self.domain = "폐쇄시간 무단 출입 감지"
        
        # 장소별 폐쇄시간 매핑 (실제 환경 반영)
        self.place_closing_hours = {
            "호텔": {"start": 23, "end": 6},   # 23:00~06:00 (일반인 출입 제한)
            "창고": {"start": 19, "end": 7},   # 19:00~07:00 (업무 외 시간)
            "공장": {"start": 19, "end": 7},   # 19:00~07:00 (야간 근무 제외)
            "학교": {"start": 18, "end": 8},   # 18:00~08:00 (수업 외 시간)
            "병원": {"start": 21, "end": 7},   # 21:00~07:00 (응급실 제외)
            "마트": {"start": 22, "end": 9},   # 22:00~09:00 (영업 외 시간)
            "상점": {"start": 22, "end": 9},   # 22:00~09:00 (영업 외 시간)
            "치과": {"start": 20, "end": 8},   # 20:00~08:00 (진료 외 시간)
            "약국": {"start": 20, "end": 8},   # 20:00~08:00 (영업 외 시간)
            "연구소": {"start": 20, "end": 8}, # 20:00~08:00 (연구 외 시간)
            "아파트": {"start": 22, "end": 7}, # 22:00~07:00 (관리사무소 폐쇄)
            "오피스텔": {"start": 22, "end": 7}, # 22:00~07:00 (관리사무소 폐쇄)
            "유치원": {"start": 19, "end": 7}  # 19:00~07:00 (보육 외 시간)
        }
        
        # 기본 장소 (50%) - 장소명만
        self.basic_places = [
            "호텔", "창고", "공장", "학교", "병원", "마트", "상점", 
            "치과", "약국", "연구소", "아파트", "오피스텔", "유치원"
        ]
        
        # 구체적 장소 (50%) - 장소+구역명
        self.specific_places = [
            "호텔 로비", "호텔 복도", "호텔 주차장", "호텔 출입구", "호텔 엘리베이터",
            "창고 A동", "창고 B동", "창고 입구", "창고 출입문", "창고 적재실",
            "공장 정문", "공장 작업장", "공장 출입구", "공장 사무실", "공장 복도",
            "학교 화장실", "학교 복도", "학교 교실", "학교 정문", "학교 강당",
            "병원 복도", "병원 접수처", "병원 대기실", "병원 엘리베이터", "병원 출입구",
            "마트 출입구", "마트 복도", "마트 매장", "마트 주차장", "마트 계산대",
            "상점 입구", "상점 매장", "상점 창고", "상점 사무실", "상점 진열실",
            "치과 접수실", "치과 대기실", "치과 진료실", "약국 입구", "약국 대기실",
            "연구소 로비", "연구소 출입구", "연구소 복도", "아파트 현관", "아파트 주차장",
            "오피스텔 입구", "오피스텔 로비", "유치원 놀이터", "유치원 교실"
        ]
        
        # 침입성 인물 표현 (침입 상황에 적합)
        self.suspicious_subjects = [
            "침입자", "무단침입자", "의심 인물", "신원미상자", "미확인 인물"
        ]
        
        # 일반 인물 표현 (정상적인 상황)
        self.normal_subjects = [
            "외부인", "행인", "신원미상자"
        ]
        
        # 현실적 시간 (10-60초)
        self.realistic_times = list(range(10, 61))
        self.baseline_times = list(range(5, 45))
        
        # 패턴 1: 시간대 → 장소 → 인물 순서
        self.pattern1_structured = [
            "{time_period} {place} {subject} {count}명 {duration}초간 체류, {standard_expr}",
            "{time_period} {place} {subject} {count}명 {duration}초간 침입, {standard_expr}",
            "{time_period} {place} {subject} {count}명 {duration}초간 출입, {standard_expr}"
        ]
        
        self.pattern1_descriptive = [
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 체류하고 있습니다, {standard_expr}",
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 침입하고 있습니다, {standard_expr}",
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 출입하고 있습니다, {standard_expr}"
        ]
        
        # 패턴 2: 장소 → 시간대 → 인물 순서
        self.pattern2_structured = [
            "{place} {time_period} {subject} {count}명 {duration}초간 체류, {standard_expr}",
            "{place} {time_period} {subject} {count}명 {duration}초간 침입, {standard_expr}",
            "{place} {time_period} {subject} {count}명 {duration}초간 출입, {standard_expr}"
        ]
        
        self.pattern2_descriptive = [
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 체류하고 있습니다, {standard_expr}",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 침입하고 있습니다, {standard_expr}",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 출입하고 있습니다, {standard_expr}"
        ]
        
        # 패턴 3: 인물 → 시간대 → 장소 순서
        self.pattern3_structured = [
            "{subject} {count}명 {time_period} {place} {duration}초간 체류, {standard_expr}",
            "{subject} {count}명 {time_period} {place} {duration}초간 침입, {standard_expr}",
            "{subject} {count}명 {time_period} {place} {duration}초간 출입, {standard_expr}"
        ]
        
        self.pattern3_descriptive = [
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 체류하고 있습니다, {standard_expr}",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 침입하고 있습니다, {standard_expr}",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 출입하고 있습니다, {standard_expr}"
        ]
        
        # 침입성 인물 활동 표현 (침입에 적합한 표현)
        self.suspicious_activities = [
            "침입", "접근", "진입", "배회", "대기", "잠입"
        ]
        
        # 일반 인물 활동 표현 (일반적인 행동)
        self.normal_activities = [
            "체류", "머물러", "배회", "대기", "접근", "진입"
        ]
        
        # 문법적으로 올바른 완료형 표현
        self.completed_activities = [
            "체류했습니다", "머물렀습니다", "활동했습니다", "배회했습니다", 
            "대기했습니다", "침입했습니다", "접근했습니다", "출입했습니다", "진입했습니다"
        ]
        
        # 현재 진행형 표현
        self.ongoing_activities = [
            "체류하고 있습니다", "머물고 있습니다", "머물러 있습니다", "배회하고 있습니다", 
            "대기하고 있습니다", "침입하고 있습니다", "접근하고 있습니다", "출입하고 있습니다", "진입하고 있습니다"
        ]
        
        # 기준 표현 다양화 (Input에서 사용할 다양한 기준 표현)
        self.standard_expressions = [
            "평상시 {standard}초", "허용 기준 {standard}초", "정상 기준 {standard}초", 
            "일반 기준 {standard}초", "기준값 {standard}초", "표준 {standard}초"
        ]
        
        # 기준 표현 매핑 (Output에서 일관된 표현 사용)
        self.standard_mapping = {
            "평상시": "평상시",
            "허용 기준": "허용 기준",
            "정상 기준": "정상 기준",
            "일반 기준": "일반 기준",
            "기준값": "기준값",
            "표준": "표준"
        }
        
        # 차이값에 따른 대응 방안 (논리적 일관성 확보)
        self.minor_response_actions = [  # 1-3초 차이 - 경미한 조치
            "상황을 지속적으로 모니터링해주세요",
            "해당 구역을 기본적으로 점검해주시기 바랍니다",
            "현재 상황을 주의 깊게 관찰해주세요",
            "일반적인 보안 절차를 유지해주시기 바랍니다",
            "추가적인 관찰이 필요한 상황입니다"
        ]
        
        self.moderate_response_actions = [  # 4-7초 차이 - 기본 대응
            "현장 담당자에게 연락해주시기 바랍니다",
            "해당 구역을 점검해주세요",
            "보안 담당자가 현장을 확인해주시기 바랍니다",
            "상황 점검을 위해 현장에 가주세요",
            "추가 확인이 필요한 상황입니다"
        ]
        
        self.serious_response_actions = [  # 8-15초 차이 - 강화된 대응
            "즉시 현장 점검을 실시해주세요",
            "경비원이 현장 확인을 실시해주시기 바랍니다",
            "보안 시스템 점검과 감시 강화가 필요합니다",
            "담당팀의 현장 출동이 필요합니다",
            "출입 통제를 강화해주세요",
            "현장 보안 강화가 필요합니다"
        ]
        
        self.critical_response_actions = [  # 16초 이상 차이 - 긴급 대응
            "즉시 경비팀 투입이 필요합니다",
            "긴급 상황에 대비하여 즉시 경보를 울리고 관리자를 파견해주세요",
            "무단 침입을 막기 위해 즉시 경비팀을 투입해주세요",
            "즉시 대응이 필요하므로 경비실에서 즉시 대응해주세요",
            "안전한 환경을 위해 현장 경비원을 보내주시기 바랍니다",
            "보안 위험을 줄이기 위해 출입문 점검과 감시 강화가 필요합니다"
        ]
        
        # 정상 상황 표현
        self.normal_responses = [
            "정상 범위 내에서 머물고 있습니다",
            "기준 시간 내에서 안전한 상황입니다",
            "허용 범위 내의 정상적인 활동입니다",
            "안전 기준을 준수하는 상황입니다",
            "정상적인 출입 활동으로 확인됩니다",
            "기준 시간을 지키는 적절한 행동입니다",
            "허용 시간 내의 안전한 활동입니다",
            "정상 범위의 일반적인 움직임입니다",
            "정상 범위 내에서 활동하고 있어 문제가 없습니다",
            "기준 시간 내에서 안전한 상황으로 판단됩니다",
            "허용 범위 내의 정상적인 활동으로 보입니다",
            "안전 기준을 준수하는 상황으로 확인됩니다",
            "정상적인 출입 활동으로 평가됩니다",
            "기준 시간을 지키는 적절한 행동으로 보입니다",
            "허용 시간 내의 안전한 활동으로 평가됩니다",
            "정상 범위의 일반적인 움직임으로 확인됩니다"
        ]
        
        # 정상 상황 마무리 표현
        self.normal_endings = [
            "현재 상황을 지속적으로 모니터링해주시기 바랍니다",
            "일반적인 보안 절차를 유지해주세요",
            "특별한 조치는 필요하지 않습니다",
            "정상적인 상황이므로 안심하셔도 됩니다",
            "계속해서 상황을 지켜봐주세요",
            "안전한 상태가 유지되고 있습니다",
            "기본적인 경계 활동을 계속해주세요",
            "현재 보안 상태는 양호합니다",
            "현재 상황 모니터링을 지속해주시기 바랍니다",
            "일반적인 보안 절차 유지가 필요합니다",
            "특별한 조치는 필요하지 않을 것으로 판단됩니다",
            "정상적인 상황으로 평가됩니다",
            "계속해서 상황 관찰이 필요합니다",
            "안전한 상태가 유지되고 있습니다",
            "기본적인 경계 활동이 필요합니다",
            "현재 보안 상태는 양호한 상태입니다"
        ]
        
        # 미래 예측 표현 (시간대별 분류로 다양성 확보)
        self.future_predictions = [
            # 단기 예측 표현
            "2시간 후 유사한 침입 시도가 있을 것으로 예상됩니다",
            "3시간 후 동일한 패턴의 접근이 예상됩니다",
            "4시간 후 비슷한 보안 이슈가 발생할 가능성이 높습니다",
            "5시간 후 같은 장소에서 비슷한 문제가 생길 수 있습니다",
            "6시간 후 추가 침입 위험이 있습니다",
            "8시간 후 동일한 상황이 재발할 수 있습니다",
            "오늘 밤 시간대에 유사한 상황이 발생할 수 있습니다",
            "새벽시간대에 비슷한 침입 시도가 있을 것으로 보입니다",
            "향후 몇 시간 내에 동일한 문제가 반복될 위험이 있습니다",
            "오늘 늦은 시간에 재침입 가능성이 높습니다",
            # 24시간 이내 예측 표현
            "24시간 이내에 비슷한 침입 시도가 있을 것으로 예상됩니다",
            "24시간 이내 유사한 보안 이슈가 발생할 수 있습니다",
            "향후 12시간 동안 주의 깊은 관찰이 필요합니다",
            "12시간 이내에 동일한 패턴의 접근이 예상됩니다",
            # 내일 시간대별 예측 표현
            "내일 오전에 유사한 상황이 발생할 수 있습니다",
            "내일 오후 시간대에 비슷한 침입 시도가 있을 것으로 예상됩니다",
            "내일 저녁에 동일한 문제가 재발할 가능성이 높습니다",
            "내일 새벽시간대에 재침입 가능성이 높습니다",
            "내일 같은 시간대에 유사한 상황이 발생할 수 있습니다",
            "내일 동시간대에 추가 침입 위험이 있습니다",
            "내일 비슷한 시간에 재침입 가능성이 높습니다",
            "내일 같은 장소에서 비슷한 문제가 생길 수 있습니다",
            # 일반적 예측 표현
            "유사한 침입 시도가 재발할 것으로 보입니다",
            "비슷한 시간에 동일한 문제가 발생할 가능성이 높습니다",
            "동일한 패턴의 접근이 반복될 위험이 있습니다",
            "이 시간대에 지속적인 문제가 예상됩니다",
            "반복적인 침입 시도가 우려됩니다",
            "비슷한 행동 패턴이 계속될 수 있습니다",
            "추가적인 보안 위험이 예측됩니다"
        ]
        
        # 미래 예측 대응 방안 (시간대별 분류로 다양성 확보)
        self.future_actions = [
            # 즉시/단기 대응 방안
            "즉시 경비 순찰 강화가 필요합니다",
            "현재 시간대부터 감시를 늘려주세요",
            "지금부터 출입 통제를 점검해주시기 바랍니다",
            "몇 시간 후를 위한 경비원 추가 배치가 필요합니다",
            "오늘 밤 시간대 모니터링을 강화해주세요",
            "새벽시간대 특별 경계를 실시해주시기 바랍니다",
            "향후 몇 시간 동안 해당 구역 집중 감시가 필요합니다",
            "오늘 늦은 시간 보안 시스템을 점검해주세요",
            # 내일 시간대별 대응 방안
            "내일 오전 경비 순찰 강화가 필요합니다",
            "내일 오후 시간대 출입 통제를 점검해주세요",
            "내일 저녁 감시를 늘려주시기 바랍니다",
            "내일 새벽시간대 경비원 추가 배치가 필요합니다",
            "내일 동시간대 모니터링을 강화해주세요",
            "내일 해당 시간대 특별 경계를 실시해주시기 바랍니다",
            "내일 같은 시간대 해당 구역 집중 감시가 필요합니다",
            "내일 비슷한 시간에 보안 시스템을 점검해주세요",
            # 24시간 이내 대응 방안
            "24시간 동안 경비 순찰 강화가 필요합니다",
            "향후 12시간 출입 통제를 점검해주시기 바랍니다",
            "12시간 동안 감시를 증가시켜주세요",
            "24시간 이내 경비원을 추가 배치해주시기 바랍니다",
            # 일반적 대응 방안
            "이 시간대를 집중 관찰해주세요",
            "해당 구역을 집중 감시해주시기 바랍니다",
            "보안 점검을 실시해주세요",
            "특별 경계 강화가 필요합니다"
        ]
        
        # Output 패턴 1: 시간대 → 장소 → 인물 순서
        self.output_pattern1 = [
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 머물러 있는 것이 감지되었습니다",
            "{time_period} {place}에서 {subject} {count}명의 {duration}초간 움직임이 관찰되었습니다",
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 머물러 있는 상황입니다",
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 출입하고 있습니다",
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 침입을 시도 중입니다",
            "{time_period} {place}에서 {subject} {count}명의 {duration}초간 침입 시도가 감지되었습니다",
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 체류했습니다",
            "{time_period} {place}에서 {subject} {count}명이 {duration}초간 접근했습니다"
        ]
        
        # Output 패턴 2: 장소 → 시간대 → 인물 순서
        self.output_pattern2 = [
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 체류하는 것이 확인되었습니다",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 대기하는 것이 발견되었습니다",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 체류 중인 것으로 파악되었습니다",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 출입을 시도하고 있습니다",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 머물렀습니다",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 활동하는 것이 확인되었습니다",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 침입을 시도하고 있습니다",
            "{place}에서 {subject} {count}명이 {time_period} {duration}초간 접근했습니다"
        ]
        
        # Output 패턴 3: 인물 → 시간대 → 장소 순서
        self.output_pattern3 = [
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 활동하는 것이 포착되었습니다",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 머물고 있습니다",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 접근해 온 것으로 나타났습니다",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 무단 출입을 시도했습니다",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 진입을 시도하고 있습니다",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 머물렀습니다",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 출입했습니다",
            "{subject} {count}명이 {time_period} {place}에서 {duration}초간 침입을 시도하고 있습니다"
        ]
        
        # 차이값에 따른 상황 표현
        self.minor_situation_expressions = [  # 1-3초 차이
            "경미한 기준 초과로 확인되었습니다", "약간의 주의가 필요한 상태로 판단됩니다", 
            "기준을 약간 넘은 것으로 나타났습니다", "작은 차이가 확인되었습니다"
        ]
        
        self.moderate_situation_expressions = [  # 4-7초 차이
            "주의가 필요한 것으로 판단됩니다", "경고 상태로 분류됩니다", "주의가 필요한 상태로 확인되었습니다",
            "경계가 필요한 것으로 나타났습니다", "주의가 요구되는 상태입니다"
        ]
        
        self.serious_situation_expressions = [  # 8-15초 차이
            "경고 상태로 분류됩니다", "위험 상태로 판단됩니다", "경계 상태로 확인되었습니다",
            "위험한 상태로 평가되었습니다", "경고가 발령되었습니다", "위험이 감지되었습니다"
        ]
        
        self.critical_situation_expressions = [  # 16초 이상 차이
            "긴급 상태로 분류됩니다", "비상 상태로 판단됩니다", "위기 상태로 확인되었습니다",
            "긴급 상태로 평가되었습니다", "비상 상태입니다", "위기가 발생했습니다"
        ]
        
        # 정상 상황 분석 문장들
        self.normal_analysis_sentences = [
            "현재 안전 기준을 준수하고 있어 문제가 없습니다",
            "기준 시간 내에서 정상적으로 머물고 있습니다",
            "허용 범위 내의 안전한 행동으로 판단됩니다",
            "정상 운영 기준에 맞는 적절한 활동입니다",
            "안전 규정을 준수하는 올바른 행동입니다",
            "기준 시간을 지키는 정상적인 움직임입니다",
            "허용 기준 내에서 안전하게 머물고 있습니다",
            "정상 범위의 적절한 출입 활동입니다"
        ]
        
        # 미래예측 분석 문장들
        self.future_analysis_sentences = [
            "이런 패턴은 반복될 가능성이 높습니다",
            "유사한 상황이 재발할 위험이 있습니다",
            "이 시간대에 지속적인 문제가 예상됩니다",
            "반복적인 침입 시도가 우려됩니다",
            "비슷한 행동 패턴이 계속될 수 있습니다",
            "동일한 문제가 다시 발생할 가능성이 높습니다",
            "이런 상황이 지속될 것으로 예상됩니다",
            "추가적인 보안 위험이 예측됩니다"
        ]
        
        # 비정상 상황 분석 문장들 - 차이값별 적절한 표현으로 분리
        self.minor_analysis_sentences = [  # 1-3초 차이 - 경미한 주의
            "기준을 약간 넘어선 상황입니다",
            "경미한 주의가 필요한 상황입니다",
            "기본적인 모니터링이 필요한 상황입니다",
            "작은 차이가 확인된 상황입니다",
            "약간의 관찰이 필요한 상황입니다",
            "경미한 기준 초과 상황입니다",
            "기본 수준의 주의가 필요한 상황입니다",
            "약간의 주의 깊은 관찰이 필요한 상황입니다"
        ]
        
        self.moderate_analysis_sentences = [  # 4-7초 차이 - 기본 대응
            "주의가 필요한 상황입니다",
            "기본 대응을 해야 하는 상황입니다",
            "경계가 필요한 상황입니다",
            "주의 깊은 관찰이 필요한 상황입니다",
            "기본적인 대응이 필요한 상황입니다",
            "경고 수준의 주의가 필요한 상황입니다",
            "적절한 대응이 필요한 상황입니다",
            "주의 상황으로 판단되는 상황입니다"
        ]
        
        self.serious_analysis_sentences = [  # 8-15초 차이 - 강화된 대응
            "강화된 대응이 필요한 상황입니다",
            "경고 상황으로 판단되는 상황입니다",
            "위험 요소가 감지된 상황입니다",
            "경계 강화가 필요한 상황입니다",
            "보안 위험이 확인된 상황입니다",
            "강화된 보안 조치가 필요한 상황입니다",
            "위험 상황으로 평가되는 상황입니다",
            "경고 수준의 대응이 필요한 상황입니다"
        ]
        
        self.critical_analysis_sentences = [  # 16초 이상 차이 - 긴급 대응
            "즉시 대응해야 하는 상황입니다",
            "긴급하게 조치가 필요한 상황입니다",
            "위기 상황으로 판단되는 상황입니다",
            "즉각적인 보안 조치가 필요한 상황입니다",
            "긴급 상황으로 평가되는 상황입니다",
            "즉시 보안 대응을 해야 하는 상황입니다",
            "비상 상황으로 판단되는 상황입니다",
            "긴급한 대응이 필요한 위기 상황입니다"
        ]
    
    def generate_realistic_times(self) -> Tuple[int, int]:
        """현실적인 시간 생성 (10-60초)"""
        duration = random.choice(self.realistic_times)
        baseline = random.choice(self.baseline_times)
        
        # 차이값이 너무 크거나 작지 않도록 조정
        if abs(duration - baseline) > 30:
            baseline = duration + random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            if baseline < 5:
                baseline = 5
            if baseline > 60:
                baseline = 60
        
        return duration, baseline
    
    def get_sentence_structure(self, situation_type: str) -> int:
        """각 상황별로 다양한 문장 개수 분포 적용"""
        if situation_type == "정상":
            return random.choices([2, 3, 4], weights=[25, 50, 25])[0]
        elif situation_type == "비정상":
            return random.choices([2, 3, 4], weights=[20, 45, 35])[0]
        else:  # 미래예측
            return random.choices([2, 3, 4], weights=[15, 50, 35])[0]
    
    def generate_input(self, situation_type: str) -> Tuple[str, int]:
        """Input 생성 - 3가지 패턴 중 선택하여 생성"""
        # 장소 선택 (50% 기본 장소, 50% 구체적 장소)
        if random.random() < 0.5:
            place = random.choice(self.basic_places)
        else:
            place = random.choice(self.specific_places)
        
        # 인물 유형에 따른 표현 선택
        if random.random() < 0.6:  # 60% 확률로 침입성 인물
            subject = random.choice(self.suspicious_subjects)
            activity = random.choice(self.suspicious_activities)
        else:  # 40% 확률로 일반 인물
            subject = random.choice(self.normal_subjects)
            activity = random.choice(self.normal_activities)
        
        count = random.randint(1, 5)
        
        # 장소별 폐쇄시간 생성
        place_type = place.split()[0]  # 첫 번째 단어가 장소 타입
        time_raw = self.generate_closed_time_for_place(place_type)
        time_period = self.format_time_for_display(time_raw)
        
        # 현실적인 시간 생성
        duration, baseline = self.generate_realistic_times()
        
        # 상황에 따른 조정
        if situation_type == "정상":
            max_reduction = min(baseline - 1, 5)
            if max_reduction > 0:
                duration = baseline - random.randint(1, max_reduction)
            else:
                duration = baseline
        elif situation_type == "미래예측":
            duration = baseline + random.randint(1, 8)
        else:  # 비정상
            duration = baseline + random.randint(1, 15)
        
        # 최소값 보장
        if duration < 1:
            duration = 1
        
        # 3가지 패턴 중 하나 선택 (균등 분포)
        pattern_number = random.randint(1, 3)
        
        # 60:40 비율로 구조형과 설명형 선택
        is_structured = random.random() < 0.60
        
        # 패턴별 템플릿 선택
        if pattern_number == 1:
            if is_structured:
                pattern = random.choice(self.pattern1_structured)
            else:
                pattern = random.choice(self.pattern1_descriptive)
        elif pattern_number == 2:
            if is_structured:
                pattern = random.choice(self.pattern2_structured)
            else:
                pattern = random.choice(self.pattern2_descriptive)
        else:  # pattern_number == 3
            if is_structured:
                pattern = random.choice(self.pattern3_structured)
            else:
                pattern = random.choice(self.pattern3_descriptive)
        
        # 다양한 기준 표현 선택
        standard_expr = random.choice(self.standard_expressions).format(standard=baseline)
        
        input_text = pattern.format(
            time_period=time_period,
            place=place,
            subject=subject,
            count=count,
            duration=duration,
            activity=activity,
            standard_expr=standard_expr
        )
    
        return input_text, pattern_number
    
    def generate_output(self, input_text: str, situation_type: str, pattern_number: int) -> str:
        """Output 생성 - 다양한 표현 패턴 유지"""
        # Input에서 정보 추출
        time_patterns = [
            r'\d{2}:\d{2}',
            r'오전 \d{1,2}시 \d{2}분',
            r'오후 \d{1,2}시 \d{2}분',
            r'새벽 \d{1,2}시 \d{2}분'
        ]
        
        time_match = None
        for pattern in time_patterns:
            time_match = re.search(pattern, input_text)
            if time_match:
                break
        
        # 장소 정보 추출
        all_places = self.basic_places + self.specific_places
        place_match = None
        for place in all_places:
            if place in input_text:
                place_match = place
                break
        
        # 기타 정보 추출
        subject_match = re.search(r'(방문자|외부인|신원미상자|행인|침입자|무단침입자|의심 인물|미확인 인물)', input_text)
        count_match = re.search(r'(\d+)명', input_text)
        duration_match = re.search(r'(\d+)초간', input_text)
        standard_match = re.search(r'(허용 기준|안전 기준|정상 기준|평상시 기준|표준 기준|일반 기준|평상시|표준|기준값)\s*(\d+)초', input_text)
        
        # 추출된 정보 사용
        time_period = time_match.group(0) if time_match else "22:30"
        place = place_match if place_match else "건물 내부"
        subject = subject_match.group(1) if subject_match else "방문자"
        count = count_match.group(1) if count_match else "1"
        duration = int(duration_match.group(1)) if duration_match else 30
        
        if standard_match:
            standard_type = standard_match.group(1)
            baseline = int(standard_match.group(2))
        else:
            standard_type = "허용 기준"
            baseline = 20
        
        # 차이값 계산
        difference = abs(duration - baseline)
        
        # 실제 상황 판단
        if duration <= baseline:
            actual_situation = "정상"
        elif situation_type == "미래예측":
            actual_situation = "미래예측"
        else:
            actual_situation = "비정상"
        
        # 문장 구조 결정
        sentence_structure = self.get_sentence_structure(actual_situation)
        
        # 첫 번째 문장 생성 (패턴별 선택)
        if pattern_number == 1:
            first_sentence = random.choice(self.output_pattern1).format(
                time_period=time_period,
                place=place,
                subject=subject,
                count=count,
                duration=duration
            )
        elif pattern_number == 2:
            first_sentence = random.choice(self.output_pattern2).format(
                time_period=time_period,
                place=place,
                subject=subject,
                count=count,
                duration=duration
            )
        else:  # pattern_number == 3
            first_sentence = random.choice(self.output_pattern3).format(
            time_period=time_period,
            place=place,
            subject=subject,
            count=count,
            duration=duration
        )
        
        # 상황별 Output 생성
        if actual_situation == "정상":
            normal_response = random.choice(self.normal_responses)
            normal_ending = random.choice(self.normal_endings)
            
            # 기준 정보 포함
            standard_info = f"{standard_type} {baseline}초 내에서"
            
            if sentence_structure == 2:
                return f"{first_sentence}. {standard_info} {normal_ending}."
            elif sentence_structure == 3:
                return f"{first_sentence}. {standard_info} {normal_response}. {normal_ending}."
            else:  # 4문장
                analysis = random.choice(self.normal_analysis_sentences)
                return f"{first_sentence}. {standard_info} {normal_response}. {analysis}. {normal_ending}."
        
        elif actual_situation == "미래예측":
            future_prediction = random.choice(self.future_predictions)
            future_action = random.choice(self.future_actions)
            
            # 기준 정보 포함 (미래예측 상황에서도 기준 정보 명시)
            if difference > 0:
                standard_info = f"{standard_type} {baseline}초를 {difference}초 초과하여"
            else:
                standard_info = f"{standard_type} {baseline}초 기준으로"
            
            if sentence_structure == 2:
                return f"{first_sentence}. {future_action}."
            elif sentence_structure == 3:
                return f"{first_sentence}. {standard_info} {future_prediction}. {future_action}."
            else:  # 4문장
                analysis = random.choice(self.future_analysis_sentences)
                return f"{first_sentence}. {standard_info} {analysis}. {future_prediction}. {future_action}."
        
        else:  # 비정상
            # 차이값에 따른 상황 표현과 대응 방안 선택
            if difference <= 3:
                situation_expr = random.choice(self.minor_situation_expressions)
                response_action = random.choice(self.minor_response_actions)
                analysis = random.choice(self.minor_analysis_sentences)
            elif difference <= 7:
                situation_expr = random.choice(self.moderate_situation_expressions)
                response_action = random.choice(self.moderate_response_actions)
                analysis = random.choice(self.moderate_analysis_sentences)
            elif difference <= 15:
                situation_expr = random.choice(self.serious_situation_expressions)
                response_action = random.choice(self.serious_response_actions)
                analysis = random.choice(self.serious_analysis_sentences)
            else:
                situation_expr = random.choice(self.critical_situation_expressions)
                response_action = random.choice(self.critical_response_actions)
                analysis = random.choice(self.critical_analysis_sentences)
            
            # 차이값 표현 다양화
            if difference <= 5:
                difference_expr = f"{standard_type} {baseline}초보다 {difference}초 더 머물러"
            elif difference <= 10:
                difference_expr = f"{standard_type} {baseline}초를 {difference}초 초과하여"
            else:
                difference_expr = f"{standard_type} {baseline}초를 {difference}초나 넘어서"
            
            if sentence_structure == 2:
                return f"{first_sentence}. {response_action}."
            elif sentence_structure == 3:
                return f"{first_sentence}. {difference_expr} {situation_expr}. {response_action}."
            else:  # 4문장
                return f"{first_sentence}. {difference_expr} {situation_expr}. {analysis}. {response_action}."
    
    def generate_dataset(self, size: int = 1000) -> List[Dict[str, str]]:
        """데이터셋 생성"""
        dataset = []
        
        # 상황별 비율 설정 (정확한 비율 맞추기)
        abnormal_count = int(size * 0.70)  # 70%
        normal_count = int(size * 0.10)    # 10%
        future_count = size - abnormal_count - normal_count  # 나머지 20%
        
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
    
    def detect_pattern_from_text(self, text: str) -> int:
        """텍스트에서 패턴을 감지 (1: 시간대→장소, 2: 장소→시간대, 3: 인물→시간대→장소)"""
        # 시간대 패턴
        time_patterns = [
            r'\d{2}:\d{2}',
            r'오전 \d{1,2}시 \d{2}분',
            r'오후 \d{1,2}시 \d{2}분',
            r'새벽 \d{1,2}시 \d{2}분'
        ]
        
        # 장소 패턴 (모든 장소 검색)
        all_places = self.basic_places + self.specific_places
        
        # 인물 패턴
        all_subjects = self.suspicious_subjects + self.normal_subjects
        
        # 각 요소의 위치 찾기
        time_pos = None
        place_pos = None
        subject_pos = None
        
        # 시간대 위치 찾기
        for pattern in time_patterns:
            match = re.search(pattern, text)
            if match:
                time_pos = match.start()
                break
        
        # 장소 위치 찾기
        for place in all_places:
            pos = text.find(place)
            if pos != -1:
                place_pos = pos
                break
        
        # 인물 위치 찾기
        for subject in all_subjects:
            pos = text.find(subject)
            if pos != -1:
                subject_pos = pos
                break
        
        # 패턴 판단
        if time_pos is not None and place_pos is not None and subject_pos is not None:
            if subject_pos < time_pos < place_pos:
                return 3  # 인물 → 시간대 → 장소
            elif time_pos < place_pos:
                return 1  # 시간대 → 장소
            elif place_pos < time_pos:
                return 2  # 장소 → 시간대
        elif time_pos is not None and place_pos is not None:
            if time_pos < place_pos:
                return 1  # 시간대 → 장소
            else:
                return 2  # 장소 → 시간대
        
        return 0  # 패턴 감지 실패
    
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
        
        # 상황 비율 검증
        situation_counts = {"비정상": 0, "정상": 0, "미래예측": 0}
        
        normal_keywords = [
            "정상 범위", "기준 시간 내", "허용 범위", "안전 기준을 준수", "정상적인 출입",
            "안전한 상황", "특별한 조치는 필요하지 않", "안심하", "문제없습니다"
        ]
        
        future_keywords = [
            "시간 후", "오늘 밤", "새벽시간대", "내일", "24시간 이내",
            "유사한 상황이 발생할", "비슷한 문제가 생길", "재발할 것으로"
        ]
        
        for item in dataset:
            output_text = item["Output"]
            
            is_future = any(keyword in output_text for keyword in future_keywords)
            if is_future:
                situation_counts["미래예측"] += 1
            else:
                is_normal = any(keyword in output_text for keyword in normal_keywords)
                if is_normal:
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
    
    def generate_closed_time_for_place(self, place_type: str) -> str:
        """장소별 폐쇄시간대 내에서 랜덤 시간 생성"""
        if place_type not in self.place_closing_hours:
            place_type = "기타"
            
        hours_info = self.place_closing_hours.get(place_type, {"start": 22, "end": 7})
        
        start_hour = hours_info["start"]
        end_hour = hours_info["end"]
        
        # 폐쇄시간대 시간 리스트 생성
        if start_hour > end_hour:
            closed_hours = list(range(start_hour, 24)) + list(range(0, end_hour + 1))
        else:
            closed_hours = list(range(start_hour, end_hour + 1))
        
        # 랜덤 시간 생성
        hour = random.choice(closed_hours)
        minute = random.randint(0, 59)
        
        return f"{hour:02d}:{minute:02d}"
        
    def format_time_for_display(self, time_str: str) -> str:
        """시간을 자연스러운 형식으로 변환"""
        hour, minute = map(int, time_str.split(':'))
        
        # 40% 확률로 24시간 형식, 60% 확률로 12시간 형식
        if random.random() < 0.4:
            return f"{hour:02d}:{minute:02d}"
        else:
            if hour == 0:
                return f"새벽 12시 {minute:02d}분"
            elif hour < 12:
                return f"오전 {hour}시 {minute:02d}분"
            elif hour == 12:
                return f"오후 12시 {minute:02d}분"
            else:
                return f"오후 {hour-12}시 {minute:02d}분"

# 사용 예시
if __name__ == "__main__":
    # 생성기 초기화
    generator = Domain5GeneratorV10()
    
    # 1000개 데이터셋 생성
    dataset = generator.generate_dataset(1000)
    
    # 검증 수행
    validation_results = generator.validate_dataset(dataset)
    
    print("🔍 데이터셋 품질 검증 결과:")
    print(f"\n📝 문장 구조 비율:")
    print(f"   2문장 구조: {validation_results['sentence_2_ratio']:.1f}%")
    print(f"   3문장 구조: {validation_results['sentence_3_ratio']:.1f}%")
    print(f"   4문장 구조: {validation_results['sentence_4_ratio']:.1f}%")
    
    print(f"\n📊 상황 비율:")
    print(f"   비정상 상황: {validation_results['abnormal_ratio']:.1f}%")
    print(f"   정상 상황: {validation_results['normal_ratio']:.1f}%")
    print(f"   미래예측 상황: {validation_results['future_ratio']:.1f}%")
    
    print(f"\n🔄 패턴 일관성 검증:")
    print(f"   패턴 1 (시간대→장소): {validation_results['pattern1_ratio']:.1f}%")
    print(f"   패턴 2 (장소→시간대): {validation_results['pattern2_ratio']:.1f}%")
    print(f"   패턴 3 (인물→시간대→장소): {validation_results['pattern3_ratio']:.1f}%")
    print(f"   패턴 일관성 비율: {validation_results['pattern_consistency_ratio']:.1f}%")
    print(f"   패턴 불일치 비율: {validation_results['pattern_inconsistent_ratio']:.1f}%")
    print(f"   패턴 미감지 비율: {validation_results['pattern_undetected_ratio']:.1f}%")
    
    # 데이터셋 저장
    output_file = "../domain5/domain5_dataset_1000.csv"
    generator.save_dataset(dataset, output_file)
    
    print("\n📊 생성된 데이터셋 샘플:")
    for i, item in enumerate(dataset[:3]):
        print(f"\n샘플 {i+1}:")
        print(f"Input: {item['Input']}")
        print(f"Output: {item['Output']}")
        print(f"Domain: {item['Domain']}")