import random
from typing import List, Dict, Tuple

class Domain5Generator:
    def __init__(self):
        self.domain = "폐쇄시간 무단 출입 감지"
        
        # 장소별 폐쇄시간 매핑 
        self.place_closing_hours = {
            "호텔": {"start": 23, "end": 6},
            "창고": {"start": 24, "end": 7},
            "공장": {"start": 24, "end": 7},
            "학교": {"start": 22, "end": 8},
            "병원": {"start": 22, "end": 7},
            "마트": {"start": 22, "end": 9},
            "백화점": {"start": 20, "end": 9},
            "치과": {"start": 19, "end": 9},
            "약국": {"start": 19, "end": 9},
            "연구소": {"start": 20, "end": 8},
            "유치원": {"start": 19, "end": 9},
            "어린이집": {"start": 19, "end": 9},
            "은행": {"start": 18, "end": 9},
            "동사무소": {"start": 18, "end": 9},
            "시청": {"start": 18, "end": 9},
            "주민센터": {"start": 18, "end": 9}
        }
        
        # 기본 장소 - 장소명만
        self.basic_places = [
            "호텔", "창고", "공장", "학교", "병원", "마트", "백화점",
            "치과", "약국", "연구소", "유치원", "어린이집", "은행", "동사무소",
            "시청", "주민센터"
        ]
        
        # 장소 + 구역명
        self.specific_places = [
            "호텔 로비", "호텔 복도", "호텔 주차장", "호텔 출입구", "호텔 후문", "호텔 옥상",
            "창고 A동", "창고 B동", "창고 사무실", "창고 출입문", "창고 적재실", "창고 출입구",
            "공장 정문", "공장 작업장", "공장 출입구", "공장 사무실", "공장 복도",
            "학교 복도", "학교 교무실", "학교 정문", "학교 강당", "학교 출입구",
            "병원 복도", "병원 접수처", "병원 대기실", "병원 출입구", "병원 출입문",
            "마트 출입구", "마트 복도", "마트 주차장", "마트 계산대",
            "백화점 출입구", "백화점 복도", "백화점 A구역", "백화점 B구역", "백화점 C구역" ,"백화점 주차장", "백화점 계산대",
            "치과 접수실", "치과 대기실", "치과 진료실", "약국 입구", "약국 대기실",
            "연구소 로비", "연구소 출입구", "연구소 복도", "유치원 놀이터", "유치원 교실",
            "어린이집 놀이터", "어린이집 교실", "은행 출입구", "은행 복도", "은행 창고",
            "동사무소 출입구", "동사무소 복도", "동사무소 사무실", "동사무소 창고", "동사무소 출입문",
            "시청 출입구", "시청 복도", "시청 사무실", "시청 창고", "시청 출입문",
            "주민센터 출입구", "주민센터 복도", "주민센터 사무실", "주민센터 창고", "주민센터 출입문"
        ]
        
        # 객체 유형 - 사람 (나중에 자동차 넣을수도 있음)
        self.object_types = ["사람"]
        
        # 침입 가능 인물 표현 (침입 상황) - output용
        self.suspicious_subjects =[
            "침입자", "무단 침입자", "의심 인물", "신원미상자", "미확인 인물", "강도"
        ]
        
        
        # 일반 인물 표현 (정상 상황) - output용
        self.normal_subjects = [
            "외부인", "행인", "사람"
        ]
        
        # 침입 현실적 시간 (30-180초), 기준 시간 (5-60초)
        self.realistic_times = list(range(30, 180))
        self.baseline_times = list(range(5, 61))
        
        # 침입 인물 구조형 명사 표현
        self.suspicious_activity_nouns = [
            "침입", "접근", "진입", "잠입", "비정상 출입", "무단 출입"
        ]
        
        # 일반 인물 구조형 명사 표현
        self.normal_activity_nouns = [
            "배회", "활동", "출입", "체류"
        ]
        
        # 꼬리 표현
        self.tail_expressions = [
            "하는 모습이", "하고 있는 모습이", "하는 상황이", "하고 있는 상황이", "하는 장면이", "하고 있는 장면이",
            "중인 정황이", "중인 상황이", "중인 장면이", "중인 모습이"
        ]
        
         # cctv 기반 관찰 표현
        self.observation_expressions = [
            "감지되었습니다", "확인되었습니다", "포착되었습니다", "탐지되었습니다", "모니터링 되었습니다", "발견되었습니다"
        ]
        
        # 미래예측 관찰 표현
        self.future_observation_expressions = [
            "할 것으로 예상됩니다", "할 우려가 있습니다", "할 가능성이 높습니다", "할 것으로 보입니다"
        ]
        # duration 표현 다양화
        self.duration_expressions = [
            "{}초간", "{}초 동안", "{}초"
        ]
        
        # 기준 표현 다양화 (Input에서 사용할 다양한 기준 표현)
        self.standard_expressions = [
            "허용 기준값", "정상 기준값", "일반 기준값", 
            "기준값", "표준값"
        ]
        
        # 정상 표현 다양화
        self.normal_activities = [
            "체류하고 있습니다", "배회하고 있습니다", 
            "출입하고 있습니다", "활동하고 있습니다"
        ]
        # 침입 표현 다양화
        self.suspicious_activities = [
            "침입하고 있습니다", "무단 출입하고 있습니다", "잠입하고 있습니다", "비정상 출입하고 있습니다",
            "접근하고 있습니다", "진입하고 있습니다"
        ]
        
        # 미래형 표현 다양화 (activities에 observation 포함)
        self.future_activities = [
            "출입 시도가 예상됩니다", "접근 가능성이 있습니다", "침입 위험이 존재합니다", 
            "출입이 우려됩니다", "비정상 접근이 예상됩니다", "무단 출입이 예상됩니다",
            "비정상 출입이 예상됩니다", "출입 시도할 것으로 예상됩니다", "접근할 가능성이 높습니다",
            "침입할 위험이 존재합니다", "출입할 우려가 있습니다", "비정상 접근할 것으로 보입니다",
            "무단 출입할 가능성이 높습니다", "비정상 출입할 것으로 예상됩니다"
        ]
        
        # 차이값별 상황 분석
        # 1-30초 차이 - 경미한 조치
        self.low_risk_analysis = [
            "보안관리 소홀로 인한 리스크가 존재합니다",
            "기본적인 보안 절차를 유지해주시기 바랍니다",
            "경미한 위험이 있습니다",
            "침입 예방 차원의 조치가 필요합니다",
            "추가적인 관찰이 필요합니다",
            "예방 차원의 조치가 필요합니다"
        ]
        
        # 30-60초 차이 - 중간 위험
        self.medium_risk_analysis = [
            "현장 담당자에게 연락해주시기 바랍니다",
            "{place}의 보안 점검을 실시해주세요",
            "보안 담당자가 현장을 확인해주시기 바랍니다",
            "상황 점검을 위해 현장에 가주세요",
            "보안 사고 위험이 있는 상황입니다",
            "중간 수전의 보안 위험이 확인되었습니다"
        ]
        
        # 61초 이상 - 높은 위험
        self.high_risk_analysis = [
            "재산 손실 위험이 있는 상황입니다",
            "중대한 보안 사고 위험이 있는 상황입니다",
            "즉각적인 보안 조치가 필요한 상황입니다",
            "심각한 보안 위험이 확인되었습니다",
            "보안기준을 심각하게 위반한 상황입니다",
            "극도로 위험한 보안 관리 실패 상황입니다"
        ]
        
        # 위험도별 조치 요청
        self.low_risk_actions = [
            "현장 담장자에게 알려서 예방적 침입 조치를 요청해주세요",
            "{place}의 보안점검을 실시해주세요",
            "보안 담당자에게 연락을 통해 {place} 침입 여부 확인을 요청해주세요",
            "상황 점검을 위해 {place}에 가주세요",
            "보안담당자에게 알려서 {place} 보안 점검을 요청해주세요",
            "{place} 확인 후 조치를 취해주세요"
        ]
        
        self.medium_risk_actions = [
            "관리자에게 알려서 {place} 보안관리 강화를 요청해주세요",
            "현장 관리자에게 안력하여 {place} 침입 안전 점검을 요청해주세요",
            "보안 담당자에게 연락을 통해 {place} 침입 여부를 확인해주세요",
            "현장 확인 후 {place} 보안 강화를 실시해주세요",
            "{place}에 모니터링을 강화해주세요",
            "{place}에 경고알림을 발생시켜주세요"
        ]
        
        self.high_risk_actions = [
            "즉시 {place}의 현장 확인을 실시해주세요",
            "즉각적인 보안 조치가 필요합니다",
            "{place}에 경고알림을 발생시키고 경비팀을 투입해주세요",
            "즉시 대응이 필요하므로 경비실에서 즉시 대응해주세요",
            "안전한 환경을 위해 {place}에 경비원을 보내주시기 바랍니다",
            "보안 위험을 줄이기 위해 {place}의 보안 점검과 감시 강화가 필요합니다"
        ]
        
        # 정상 상황 응답
        self.normal_responses = [
            "정상 범위 내에서 머물고 있습니다",
            "허용 범위 내의 정상적인 활동입니다",
            "안전 기준을 준수하는 상황입니다",
            "정상적인 출입 활동으로 확인됩니다",
            "허용 시간 내의 안전한 활동입니다",
            "정상 범위의 일반적인 움직임입니다",
            "정상 범위 내에서 활동하고 있어 문제가 없습니다",
            "허용 범위 내의 정상적인 활동으로 보입니다",
            "안전 기준을 준수하는 상황으로 확인됩니다",
            "정상적인 출입 활동으로 평가됩니다",
            "허용 시간 내의 안전한 활동으로 평가됩니다",
            "정상 범위의 일반적인 움직임으로 확인됩니다",
            "기준을 준수하는 적절한 행동입니다",
            "기준 내에서 안전한 상황으로 판단됩니다",
            "기준을 지키는 적절한 행동으로 보입니다"
        ]
        
        # 정상 상황 대응 표현
        self.normal_actions = [
            "현재 상황을 지속적으로 모니터링해주시기 바랍니다",
            "일반적인 보안 절차를 유지해주시기 바랍니다",
            "특별한 조치는 필요하지 않습니다",
            "정상적인 상황이므로 안심하셔도 됩니다",
            "계속해서 상황을 지속적으로 모니터링해주시기 바랍니다",
            "특별한 조치는 필요하지 않을 것으로 판단됩니다",
            "정상적인 상황으로 평가됩니다",
            "안전한 상태가 유지되고 있습니다",
            "기본적인 경계 활동을 계속해주시기 바랍니다",
            "현재 보안 상태는 양호합니다",
            "일반적인 보안 절차 유지가 필요합니다",
            "정상적인 상황으로 평가됩니다"
        ]
        
        # 미래 예측 분석 및 조치
        self.future_risk_analysis = [
            "추가 침입 위험이 있습니다",
            "비슷한 패턴의 침입 시도가 예상됩니다",
            "비슷한 보안 이슈가 발생할 가능성이 높습니다",
            "유사한 침입 시도가 있을 것으로 예상됩니다",
            "추가적인 보안 위험이 예측됩니다",
            "{place}에서 비슷한 문제가 생길 수 있습니다",
            "동일한 패턴의 접근이 예상됩니다"
        ]
        
        # 미래 예측 대응 방안
        self.future_actions = [
            "{place} 예방적 보안 관리를 강화해주세요",
            "보안관리자에게 순찰 및 감독을 요청해주세요",
            "보안 담당자에게 알려서 추가 보안 감시를 요청해주세요",
            "경비팀에게 연락하여 지속적인 보안 관리를 당부해주세요",
            "보안 관리자에게 알려서 {place}에 추가 보안 감시를 요청해주세요",
            "{place}에 경비팀을 추가 배치하여 보안 강화를 실시해주세요",
            "현장 대응이 필요합니다",
            "모니터링을 강화해주세요",
            "추가 경계 활동을 실시해주세요",
            "보안 점검을 요청해주세요",
            "현장 확인을 실시해주세요",
            "경고 알림을 발생시켜주세요"
        ]
        
        # 구조형 input 필드 정의 (기준 표현은 동적으로 선택)
        self.normal_fields = [
            ("장소", "{place}"),
            ("위험도", "정상"),
            ("측정값", "{duration}초"),
            ("{standard_type}", "{baseline}초"),
            ("시간", "{time}"),
            ("객체수", "{count}명"),
            ("객체유형", "{subject}"),
            ("차이", "{diff}초")
        ]
        
        self.suspicious_fields = [
            ("장소", "{place}"),
            ("위험도", "{risk_level}"),
            ("측정값", "{duration}초"),
            ("{standard_type}", "{baseline}초"),
            ("시간", "{time}"),
            ("객체수", "{count}명"),
            ("객체유형", "{subject}"),
            ("차이", "{diff}초")
        ]
        
        self.prediction_fields = [
            ("예측시간", "{prediction_time}"),
            ("장소", "{place}"),
            ("최근출입횟수", "{recent_count}회"),
            ("반복성", "{repetition}"),
            ("예상객체수", "{count}명"),
            ("예상측정값", "{duration}초"),
            ("{standard_type}", "{baseline}초"),
            ("예상차이", "{diff}초"),
            ("예측위험도", "{risk_level}")
        ]
        
        # 위험도 표현
        self.risk_levels = {
            "정상": "정상",
            "비정상": ["높음", "중간", "낮음"],
            "미래예측": ["높음", "중간", "낮음"]
        }
        
        # 반복성 표현
        self.repetition_expressions = ["있음", "없음"]
        
        # 출입 이력/기록 표현 (1개 메소드, 내용 다양)
        self.history_patterns = [
            "출입 이력이 있으며",
            "출입 기록이 있으며",
            "출입 데이터가 있으며",
            "출입 통계가 있으며",
            "출입 기록을 보면",
            "출입 이력을 보면",
            "출입 데이터를 보면",
            "과거 기록을 보면"
        ]
        
        # 패턴 분석 표현 (1개 메소드, 내용 다양)
        self.analysis_patterns = [
            "출입 패턴 분석 결과",
            "출입 이력 분석 결과",
            "출입 데이터 분석 결과",
            "패턴 분석 결과",
            "이력 분석 결과",
            "데이터 분석 결과"
        ]
        
        # 4문장일떄 추가 표현
        self.four_sentence_expressions = [
            "보안 점검은 선택이 아닌 필수 입니다",
            "철저한 관찰이 보안 사고를 예방합니다",
            "출입 확인은 우리의 안전을 지키는 중요한 작업입니다",
            "보안 관리는 우리의 소중한 재산을 지키는 데 큰 도움이 됩니다",
            "정확한 판단과 빠른 대응이 피해를 최소화합니다",
            "보안은 함께 지켜야 할 우리의 책임입니다",
            "지속적인 관심이 안전한 환경을 만듭니다"
        ]
        
        # 연결어 리스트 (비교 → 분석 연결용) - 받침 유무에 따라 분리
        # 받침 없는 경우 (예: "기준", "수치")
        self.connection_no_batchim = [
            "여서", "로서", "로", "으로"
        ]
        
        # 받침 있는 경우 (예: "상태", "상황", "수치")
        self.connection_with_batchim = [
            "이기 때문에", "이어서", "이므로", "이기에"
        ]
        
        self.baseline_comparisons = {
            "equal": [
                "와 정확히 일치하는 상태",
                "과 동일한 수준의 상황",
                "기준과 정확히 일치하는 상태"
            ],
            "over": [
                "기준 {baseline}초보다 {diff}초 초과된 {duration}초간 체류한 상태",
                "{standard_type} {baseline}초보다 {diff}초 초과된 {duration}초간 머무른 상황",
                "실제 {duration}초 체류로 기준 {baseline}초보다 {diff}초 초과한 상태",
                "{baseline}초 기준을 {diff}초 초과한 {duration}초간 체류한 상황",
                "기준 {baseline}초보다 {diff}초 더 체류한 {duration}초간의 상태"
            ],
            "under": [
                "기준 {baseline}초보다 {diff}초 적게 체류한 {duration}초간의 상태",
                "{standard_type} {baseline}초보다 {diff}초 적게 체류한 {duration}초간 머무른 상황",
                "실제 {duration}초 체류로 기준 {baseline}초보다 {diff}초 적게 체류한 상태",
                "{baseline}초 기준보다 {diff}초 짧은 {duration}초간 체류한 상황",
                "기준 {baseline}초보다 {diff}초 적게 체류한 {duration}초간의 상태"
            ] 
        }
        
        # 미래예측 비교 템플릿 (하드코딩 최소화)
        self.future_comparisons = {
            "over": [
                "최근 {recent_count}회의 {history_pattern} 예상 체류시간 {duration}초는 {standard_type} {baseline}초보다 {diff}초 초과된 수치{connection}",
                "최근 {recent_count}회의 {analysis_pattern} 반복성 {repetition}이며, 예상 {duration}초 체류는 {standard_type} {baseline}초 대비 {diff}초 초과{connection}",
                "과거 {recent_count}회의 {history_pattern} {duration}초 체류 예상은 기준 {baseline}초보다 {diff}초 초과한 수치{connection}",
                "{recent_count}회의 {analysis_pattern} {repetition} 패턴을 보이며, {duration}초 예상 체류는 기준 {baseline}초보다 {diff}초 초과{connection}",
                "최근 {recent_count}회의 {history_pattern} {duration}초 체류 예상은 {standard_type} {baseline}초 대비 {diff}초 초과{connection}"
            ],
            "under": [
                "최근 {recent_count}회의 {history_pattern} 예상 체류시간 {duration}초는 {standard_type} {baseline}초보다 {diff}초 적은 수치{connection}",
                "최근 {recent_count}회의 {analysis_pattern} 반복성 {repetition}이며, 예상 {duration}초 체류는 {standard_type} {baseline}초 대비 {diff}초 적음{connection}",
                "과거 {recent_count}회의 {history_pattern} {duration}초 체류 예상은 기준 {baseline}초보다 {diff}초 적은 수치{connection}",
                "{recent_count}회의 {analysis_pattern} {repetition} 패턴을 보이며, {duration}초 예상 체류는 기준 {baseline}초보다 {diff}초 적음{connection}",
                "최근 {recent_count}회의 {history_pattern} {duration}초 체류 예상은 {standard_type} {baseline}초 대비 {diff}초 적음{connection}"
            ]
        }
        
        # --- Output 템플릿/표현 관리 ---
        self._init_output_templates()
        # 상황별 인물 표현 매핑
        self.subject_role_map = {
            "정상": self.normal_subjects,
            "비정상": self.suspicious_subjects,
            "미래예측": self.normal_subjects
        }
        
    def _init_output_templates(self):
        # 정상 상황 도입부 템플릿
        self.normal_opening_templates = {
            "time_first": [
                "{time}경 {place}에서 {count}명의 {subject}{particle} {activity_noun} {tail} {observation}",
                "{time}에 {place}에서 {count}명의 {subject}{particle} {activity_noun} {tail} {observation}"
            ],
            "place_first": [
                "{place}에서 {count}명의 {subject}{particle} {time}경 {activity_noun} {tail} {observation}",
                "{place}에서 {count}명의 {subject}{particle} {time}에 {activity_noun} {tail} {observation}"
            ],
            "subject_first": [
                "{count}명의 {subject}{particle} {place}에서 {time}경 {activity_noun} {tail} {observation}",
                "{subject} {count}명이 {place}에서 {activity_noun} {tail} {time}경 {observation}"
            ]
        }
        # 비정상 상황 도입부 템플릿
        self.abnormal_opening_templates = {
            "time_first": [
                "{time}경 {place}에서 {count}명의 {subject}{particle} {activity_noun} {tail} {observation}",
                "{time}에 {place}에서 {count}명의 {subject}{particle} {activity_noun} {tail} {observation}"
            ],
            "place_first": [
                "{place}에서 {count}명의 {subject}{particle} {time}경 {activity_noun} {tail} {observation}",
                "{place}에서 {count}명의 {subject}{particle} {time}에 {activity_noun} {tail} {observation}"
            ],
            "subject_first": [
                "{count}명의 {subject}{particle} {place}에서 {time}경 {activity_noun} {tail} {observation}",
                "{subject} {count}명이 {place}에서 {activity_noun} {tail} {time}경 {observation}"
            ]
        }
        # 미래예측 상황 도입부 템플릿
        self.prediction_opening_templates = {
            "time_first": [
                "{prediction_time}경 {place}에서 {count}명의 {subject}{particle} {activity_noun}{observation}",
                "{prediction_time}에 {place}에서 {count}명의 {subject}{particle} {activity_noun}{observation}"
            ],
            "place_first": [
                "{place}에서 {count}명의 {subject}{particle} {prediction_time}경 {activity_noun}{observation}",
                "{place}에서 {prediction_time}에 {count}명의 {subject}{particle} {activity_noun}{observation}"
            ],
            "subject_first": [
                "{count}명의 {subject}{particle} {place}에서 {prediction_time}경 {activity_noun}{observation}",
                "{subject} {count}명{particle} {place}에서 {prediction_time}경 {activity_noun}{observation}"
            ]
        }
        
        self.shuffle_rate = 0.15

    # 조사 생성 함수
    def get_subject_particle(self, word: str) -> str:
        """주어 조사 생성 (이/가)"""
        if not word:
            return "이"
        
        # "명"으로 끝나는 경우 특별 처리
        if word.endswith("명"):
            return "이"
        
        # 숫자로 끝나는 경우 (예: "2명", "3명")
        if word[-1].isdigit():
            return "이"
        
        last_char = word[-1]
        code = ord(last_char) - ord("가")
        return "이" if code % 28 > 0 else "가"
    
    # 목격적 표현 생성
    def get_object_particle(self, word: str) -> str:
        """목격적 표현 생성"""
        if not word:
            return "을"
        last_char = word[-1]
        code = ord(last_char) - ord("가")
        return "을" if code % 28 > 0 else "를"
    
    # 문장 끝 마침표 생성
    def ensure_period(self, text: str) -> str:
        """문장 끝에 마침표 추가"""
        text = text.strip()
        return text if text.endswith(".") else text + "."
    
    def generate_realistic_times(self) -> Tuple[int, int]:
        """
        현실적인 침입 시간 생성 (30-180초), 기준 시간 (5-60초)
        차이값 범위 : 1-30초 차이 - 경미한 조치
                    30-60초 차이 - 중간 위험
                    61초 이상 - 높은 위험
        """
        risk_ratios = [0.1, 0.3, 0.6]
        risk_level = random.choices(range(3), weights=risk_ratios)[0]
        baseline = random.choice(range(5, 61))
        offset = random.choice(
            range(1, 31) if risk_level == 0 else
            range(31, 61) if risk_level == 1 else
            range(61, 181)
        )
        
        duration = min(baseline + offset, 180)
        return duration, baseline
    
    def format_time_for_output(self, time_str: str, for_prediction: bool = False) -> str:
        """hh:mm → 한글 또는 그대로 출력 (output용)
        for_prediction=True일 경우 시간만 표시 (미래예측용)
        """
        hour, minute = map(int, time_str.split(":"))
        
        if for_prediction:
            # 미래예측: 시간만 표시
            if random.random() < 0.5:
                return f"{hour}시"
            else:
                if hour == 0:
                    return f"오전 12시"
                elif hour < 12:
                    return f"오전 {hour}시"
                elif hour == 12:
                    return f"오후 12시"
                else:
                    return f"오후 {hour-12}시"
        else:
            # 일반: 시간+분 표시
            if random.random() < 0.5:
                return f"{hour:02d}:{minute:02d}"
            else:
                if hour == 0:
                    return f"오전 12시 {minute}분"
                elif hour < 12:
                    return f"오전 {hour}시 {minute}분"
                elif hour == 12:
                    return f"오후 12시 {minute}분"
                else:
                    return f"오후 {hour-12}시 {minute}분"
        
    def generate_closed_time_for_place(self, place_type: str, hour_only: bool = False) -> str:
        """장소별 폐쇄 시간대 내 랜덤 시각 생성(hh:mm)
        hour_only=True일 경우 분은 항상 00으로 고정 (미래예측용)
        """
        hours_info = self.place_closing_hours[place_type]
        start, end = hours_info["start"] % 24, hours_info["end"] % 24
        closed_hours = list(range(start, end)) if start < end else list(range(start, 24)) + list(range(0, end))
        hour = random.choice(closed_hours)
        minute = 0 if hour_only else random.randint(0, 59)
        return f"{hour:02d}:{minute:02d}"
    
    def get_sentence_structure(self, situation_type: str) -> int:
        """상황별 문장 구조 결정 (3문장 60%, 4문장 40%)"""
        return random.choices([3, 4], weights=[60, 40])[0]
    
    def select_place(self) -> Tuple[str, str]:
        """
        장소를 선택 (기본 장소 , 구체 구역 포함 장소)
        - 기본 장소 : 40%
        - 구체 구역 포함 장소 : 60%
        -> 반환 : (place, place_type)
        """
        if random.random() < 0.4:
            place = random.choice(self.basic_places)
        else:
            place = random.choice(self.specific_places)
        place_type = place.split()[0]
        return place, place_type
    
    def generate_random_pattern(self, fields: List[Tuple[str, str]], pattern_key: str, full_shuffle: bool = False) -> str:
        """필드 리스트를 받아서 랜덤 패턴으로 구조형 input 생성
        full_shuffle=True: 완전 랜덤 셔플링 (10-20% 샘플용)
        full_shuffle=False: 패턴 키 기반 분류 + 부분 랜덤 셔플링 (80-90% 샘플용)
        """
        if full_shuffle:
            # 완전 랜덤 셔플링: 모든 필드를 랜덤하게 섞기
            shuffled_fields = fields.copy()
            random.shuffle(shuffled_fields)
            all_fields = shuffled_fields
        else:
            # 패턴 키 기반 분류 + 부분 랜덤 셔플링
            if pattern_key == "place_first":
                first_field = ("장소", "{place}")
            elif pattern_key == "time_first":
                # 미래 예측의 경우 '예측시간' 사용
                if any("예측시간" in field[0] for field in fields):
                    first_field = ("예측시간", "{prediction_time}")
                else:
                    first_field = ("시간", "{time}")
            elif pattern_key == "subject_first":
                # 미래 예측의 경우 '예상객체 수' 사용
                if any("예상객체수" in field[0] for field in fields):
                    first_field = ("예상객체수", "{count}명")
                else:
                    first_field = ("객체유형", "{subject}")
            else:
                first_field = random.choice(fields)
            
            # 첫 번째 필드를 제외한 나머지 필드들
            remaining_fields = [f for f in fields if f != first_field]
            
            # 나머지 필드들을 랜덤하게 섞기
            random.shuffle(remaining_fields)
            
            # 모든 필드를 조합
            all_fields = [first_field] + remaining_fields
        
        # 구조형 input 문자열 생성
        pattern_parts = []
        for field_name, field_template in all_fields:
            pattern_parts.append(f"{field_name}: {field_template}")
        
        return ", ".join(pattern_parts)
    
    def get_appropriate_connection(self, last_word: str) -> str:
        """마지막 단어의 받침 유무에 따라 적절한 연결어 선택"""
        if not last_word:
            return random.choice(self.connection_with_batchim)
        
        # 한글 받침 규칙을 활용한 동적 판단
        has_batchim = self.has_batchim(last_word)
        
        if has_batchim:
            return random.choice(self.connection_with_batchim)
        else:
            return random.choice(self.connection_no_batchim)
    
    def has_batchim(self, word: str) -> bool:
        """한글 단어의 받침 유무를 판단"""
        if not word:
            return False
        
        # 마지막 글자가 한글이 아닌 경우 기본값
        last_char = word[-1]
        if not ('가' <= last_char <= '힣'):
            return False
        
        # 한글 받침 계산: (유니코드 - '가') % 28
        # 0이면 받침 없음, 1-27이면 받침 있음
        code = ord(last_char) - ord('가')
        return (code % 28) > 0
        
    def extract_last_noun(self, text: str) -> str:
        """텍스트에서 마지막 명사를 추출"""
        # 텍스트를 단어로 분리
        words = text.split()
        
        # 마지막 단어부터 역순으로 검사하여 명사 찾기
        for word in reversed(words):
            # 숫자나 특수문자가 포함된 단어 제외
            if any(char.isdigit() or char in "{}" for char in word):
                continue
                
            # 한글이 포함된 단어만 선택
            if any(ord(char) >= ord('가') and ord(char) <= ord('힣') for char in word):
                return word
        
        # 명사를 찾지 못한 경우 마지막 단어 반환
        return words[-1] if words else ""
        
    def get_baseline_diff_expression(self, duration: int, baseline: int, standard_type: str) -> str:
        """기준 시간과 실제 체류 시간의 차이에 따른 설명 문장 생성 (연결어 포함)"""
        diff = duration - baseline

        if diff == 0:
            comparison = f"{standard_type} {baseline}초 {random.choice(self.baseline_comparisons['equal'])}"
        elif diff > 0:
            template = random.choice(self.baseline_comparisons['over'])
            # 새로운 템플릿들은 duration과 baseline을 직접 사용
            if any(keyword in template for keyword in ['{duration}', '{baseline}', '{standard_type}']):
                comparison = template.format(diff=abs(diff), duration=duration, baseline=baseline, standard_type=standard_type)
            else:
                # 기존 템플릿들은 standard_type과 함께 사용
                comparison = f"{standard_type} {baseline}초 {template.format(diff=abs(diff))}"
        else:
            template = random.choice(self.baseline_comparisons['under'])
            # 새로운 템플릿들은 duration과 baseline을 직접 사용
            if any(keyword in template for keyword in ['{duration}', '{baseline}', '{standard_type}']):
                comparison = template.format(diff=abs(diff), duration=duration, baseline=baseline, standard_type=standard_type)
            else:
                # 기존 템플릿들은 standard_type과 함께 사용
                comparison = f"{standard_type} {baseline}초 {template.format(diff=abs(diff))}"
        
        # 마지막 단어의 받침 유무에 따라 적절한 연결어 선택
        last_word = self.extract_last_noun(comparison)  # 마지막 명사 추출
        connection = self.get_appropriate_connection(last_word)
        
        return f"{comparison}{connection}"
        
    def select_situation_type(self) -> str:
        """상황별 비율에 따라 랜덤하게 상황 선택
        정상: 15%, 미래예측: 15%, 비정상: 70%
        """
        return random.choices(
            ["정상", "미래예측", "비정상"], 
            weights=[15, 15, 70]
        )[0]
    
    def generator_input(self, situation_type: str = None) -> Tuple[str, Dict]:
        """구조형 input 문장과 관련 정보 생성
        situation_type이 None이면 비율에 따라 자동 선택
        """
        if situation_type is None:
            situation_type = self.select_situation_type()
            
        place, place_type = self.select_place()
        raw_time = self.generate_closed_time_for_place(place_type, hour_only=(situation_type == "미래예측"))
        # input에서는 객체 유형만 사용 - 사람
        subject = random.choice(self.object_types)
        count = random.randint(1, 5)
        duration, baseline = self.generate_realistic_times()

        # 상황별 체류시간 조정
        if situation_type == "정상":
            duration = max(1, baseline - random.randint(1, min(baseline -1, 5))) if baseline > 1 else 1
        elif situation_type == "미래예측":
            duration = baseline + random.randint(1, 10)
        else:
            duration = baseline + random.randint(5, 15)

        # 차이값 계산
        diff = duration - baseline
        # 패턴 선택 및 셔플링 전략 결정
        pattern_key = random.choice(["time_first", "place_first", "subject_first"])
        # 하이브리드 접근법: self.shuffle_rate 비율로 완전 랜덤
        full_shuffle = random.random() < self.shuffle_rate

        # 위험도 결정
        if situation_type == "정상":
            risk_level = "정상"
        else:
            if abs(diff) <= 30:
                risk_level = random.choice(["낮음", "중간"])
            elif abs(diff) <= 60:
                risk_level = random.choice(["중간", "높음"])
            else:
                risk_level = "높음"

        # 기준 표현 선택
        standard_type = random.choice(self.standard_expressions)

        # 필드 선택 및 패턴 생성
        fields = (
            self.normal_fields if situation_type == "정상" else
            self.prediction_fields if situation_type == "미래예측" else
            self.suspicious_fields
        )

        # 하이브리드 랜덤 패턴 생성
        input_text = self.generate_random_pattern(fields, pattern_key, full_shuffle)

        # 미래 예측 전용 데이터
        if situation_type == "미래예측":
            prediction_time = raw_time
            recent_count = random.randint(1, 10)
            repetition = random.choice(self.repetition_expressions)
            
            input_text = input_text.format(
                prediction_time=prediction_time,
                place=place,
                recent_count=recent_count,
                repetition=repetition,
                count=count,
                duration=duration,
                baseline=baseline,
                diff=diff,
                risk_level=risk_level,
                standard_type=standard_type
            )
        else:
            input_text = input_text.format(
                place=place,
                risk_level=risk_level,
                duration=duration,
                baseline=baseline,
                time=raw_time,
                count=count,
                subject=subject,
                diff=diff,
                standard_type=standard_type
            )

        return input_text, {
            "place": place,
            "subject": subject,
            "count": count,
            "duration": duration,
            "baseline": baseline,
            "diff": diff,
            "pattern_key": pattern_key,
            "full_shuffle": full_shuffle,
            "situation_type": situation_type,
            "risk_level": risk_level,
            "sentence_structure": self.get_sentence_structure(situation_type),
            "time": raw_time,
            "prediction_time": raw_time if situation_type == "미래예측" else None,
            "standard_type": standard_type
        }

    def generator_output(self, meta: Dict) -> str:
        """
        구조형 input meta 정보를 바탕으로 자연어 output 안내문 생성
        - 문장 수: 3~4문장 (3문장 60%, 4문장 40%)
        - 상황 유형: 정상/비정상/미래예측
        - input의 pattern_key를 받아 도입부 패턴 생성
        - 시간 표현은 50% 확률로 한글/숫자(hh:mm) 랜덤
        - 템플릿/표현은 self 속성으로 관리
        """
        situation = meta["situation_type"]
        pattern_key = meta["pattern_key"]
        structure = meta["sentence_structure"]
        place = meta["place"]
        count = meta["count"]
        duration = meta["duration"]
        baseline = meta["baseline"]
        diff = meta["diff"]
        risk_level = meta["risk_level"]
        
        # 시간 정보
        if situation == "미래예측":
            prediction_time = meta["prediction_time"]
            time_display = self.format_time_for_output(prediction_time, for_prediction=True)
        else:
            raw_time = meta.get("time", "00:00")
            time_display = self.format_time_for_output(raw_time)
            
        # 인물 표현
        subject_expr = random.choice(self.subject_role_map[situation])
        full_subject = f"{count}명의 {subject_expr}"
        particle = self.get_subject_particle(full_subject)
        
        #도입부 템플릿 및 요소 선택
        if situation == "정상":
            opening_tpl = random.choice(self.normal_opening_templates[pattern_key])
            activity_noun = random.choice(self.normal_activity_nouns)
            tail = random.choice(self.tail_expressions)
            observation = random.choice(self.observation_expressions)
        elif situation == "비정상":
            opening_tpl = random.choice(self.abnormal_opening_templates[pattern_key])
            activity_noun = random.choice(self.suspicious_activity_nouns)
            tail = random.choice(self.tail_expressions)
            observation = random.choice(self.observation_expressions)
        else:
            opening_tpl = random.choice(self.prediction_opening_templates[pattern_key])
            activity_noun = random.choice(self.future_activities)
            tail = ""
            observation = ""  # 미래예측에서는 activities에 observation이 포함되어 있음
            
        # 도입 문장 생성
        if situation == "미래예측":
            opening = opening_tpl.format(
                prediction_time=time_display,
                place=place,
                count=count,
                subject=subject_expr,
                particle=particle,
                activity_noun=activity_noun,
                observation=observation
            )
        else:
            opening = opening_tpl.format(
                time=time_display,
                place=place,
                count=count,
                subject=subject_expr,
                particle=particle,
                activity_noun=activity_noun,
                tail=tail,
                observation=observation
            )
        
        sentences = [self.ensure_period(opening)]

        # 기준 문장 + 분석 문장 분리 (정상/비정상)
        if situation in["정상", "비정상"]:
            standard_type = meta["standard_type"]
            baseline_diff_expr = self.get_baseline_diff_expression(duration, baseline, standard_type)
            
            if situation == "정상":
                analysis = random.choice(self.normal_responses)
            else:
                if risk_level == "낮음":
                    analysis = random.choice(self.low_risk_analysis)
                elif risk_level == "중간":
                    analysis = random.choice(self.medium_risk_analysis).format(place=place)
                else:
                    analysis = random.choice(self.high_risk_analysis)
            
            # 문장 분리
            sentences.append(baseline_diff_expr)
            sentences.append(self.ensure_period(analysis))
        else:
            # 미래예측: 비교 + 분석 + 조치 구조
            standard_type = meta["standard_type"]
            recent_count = meta.get("recent_count", random.randint(1, 10))
            repetition = meta.get("repetition", random.choice(self.repetition_expressions))
            history_pattern = random.choice(self.history_patterns)
            analysis_pattern = random.choice(self.analysis_patterns)
            
            # 비교 문장 생성
            if diff > 0:
                comparison_template = random.choice(self.future_comparisons["over"])
            else:
                comparison_template = random.choice(self.future_comparisons["under"])
            
            comparison = comparison_template.format(
                recent_count=recent_count,
                history_pattern=history_pattern,
                analysis_pattern=analysis_pattern,
                duration=duration,
                standard_type=standard_type,
                baseline=baseline,
                diff=abs(diff),
                repetition=repetition,
                connection="{connection}"
            )
            
            last_word = self.extract_last_noun(comparison)
            connection = self.get_appropriate_connection(last_word)
            comparison = comparison.replace("{connection}", connection)
            
            analysis = random.choice(self.future_risk_analysis).format(place=place)

            # 문장 분리
            sentences.append(comparison)
            sentences.append(self.ensure_period(analysis))
            
        # 조치 문장
        if situation == "정상":
            action = random.choice(self.normal_actions)
        elif situation == "비정상":
            if risk_level == "낮음":
                action = random.choice(self.low_risk_actions).format(place=place)
            elif risk_level == "중간":
                action = random.choice(self.medium_risk_actions).format(place=place)
            else:
                action = random.choice(self.high_risk_actions).format(place=place)
        else:
            action = random.choice(self.future_actions).format(place=place)
        
        sentences.append(self.ensure_period(action))
        
        # 4문장일 경우 추가 마무리 문장
        if structure == 4:
            extra = random.choice(self.four_sentence_expressions)
            sentences.append(self.ensure_period(extra))

        return " ".join(sentences)
        
            
# input-output 쌍 테스트
if __name__ == "__main__":
    print("✅ 실행 확인: Domain 5 Input-Output 쌍 테스트 시작")
    generator = Domain5Generator()
    
    # 비율 테스트 (정상 15%, 미래예측 15%, 비정상 70%)
    print("\n=== 비율 테스트 (15개 샘플) ===")
    situation_counts = {"정상": 0, "미래예측": 0, "비정상": 0}
    shuffle_counts = {"패턴키 기반": 0, "완전 랜덤": 0}
    
    for i in range(15):
        input_text, meta = generator.generator_input()
        output_text = generator.generator_output(meta)
        situation_type = meta["situation_type"]
        full_shuffle = meta["full_shuffle"]
        situation_counts[situation_type] += 1
        shuffle_counts["완전 랜덤" if full_shuffle else "패턴키 기반"] += 1
        shuffle_label = "[완전 랜덤]" if full_shuffle else "[패턴키 기반]"
        print(f"\n--- 샘플 {i+1} ---")
        print(f"[{situation_type}]{shuffle_label}")
        print(f"Input: {input_text}")
        print(f"Output: {output_text}")
    
    print(f"\n=== 비율 결과 ===")
    total = sum(situation_counts.values())
    for situation, count in situation_counts.items():
        percentage = (count / total) * 100
        print(f"{situation}: {count}개 ({percentage:.1f}%)")
    
    print(f"\n=== 셔플링 전략 결과 ===")
    total_shuffle = sum(shuffle_counts.values())
    if total_shuffle > 0:
        for strategy, count in shuffle_counts.items():
            percentage = (count / total_shuffle) * 100
            print(f"{strategy}: {count}개 ({percentage:.1f}%)")
    else:
        print("셔플링 샘플 없음")
    
    # 개별 상황별 input-output 쌍 테스트
    print("\n=== 개별 상황별 Input-Output 쌍 테스트 ===")
    for situation in ["정상", "비정상", "미래예측"]:
        print(f"\n--- {situation} 상황 ---")
        for i in range(2):
            input_text, meta = generator.generator_input(situation)
            output_text = generator.generator_output(meta)
            print(f"\n[샘플 {i+1}]")
            print(f"Input: {input_text}")
            print(f"Output: {output_text}")