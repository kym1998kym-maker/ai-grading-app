# -*- coding: utf-8 -*-
"""
2회고사 서논술형 자동 채점 보조 도구 (Streamlit)

⚠️ 이 앱은 '채점 보조 도구'입니다.
   - 빈칸형(서논술형1)과 명칭 판정(서논술형2)은 규칙 기반으로 비교적 안정적으로 채점됩니다.
   - 창의적 서술(서논술형3의 시각/청각 요소)은 문장 자체가 자유도가 높아
     자동 채점 결과를 참고용 '추천 점수'로만 사용하고, 최종 확정은 교사가 확인해야 합니다.

실행 방법: streamlit run app.py
"""

import streamlit as st

# =========================================================
# 1. 규칙(RUBRIC) 정의 — 이전에 정리한 채점기준표를 그대로 데이터로 옮김
# =========================================================

SETS = {
    1: {
        "title": "세트 1. 사회적 촉진과 억제",
        "q1": {
            "total": 3.0,
            "items": [
                {
                    "id": "㉡", "label": "효율적인 환경 및 방법", "max": 1.5, "mode": "proportional",
                    "groups": [
                        ["혼자", "단독", "홀로", "개인적으로"],
                        ["차분", "침착", "안정적으로"],
                        ["충분히 연습", "익숙해질 때까지", "반복"],
                    ],
                    "misconceptions": ["함께", "모임", "여러 사람"],
                    "model_answers": [
                        "충분히 연습하며 익숙해질 때까지 혼자 집중하는 시간을 가짐",
                        "익숙해질 때까지 차분히 혼자 집중함",
                    ],
                },
                {
                    "id": "㉢", "label": "관련된 심리 현상", "max": 1.5, "mode": "tiered",
                    "exact": ["사회적 억제"],
                    "paraphrase_groups": [["사회적 촉진의 반대", "타인의 존재가 수행을 방해", "억제되는 현상"]],
                    "misconceptions": ["사회적 촉진"],
                    "model_answers": ["사회적 억제 (또는: 사회적 촉진의 반대 현상)"],
                },
            ],
        },
        "q2": {
            "total": 4.0,
            "sentence1": {
                "label": "쉬운 과제 문장", "expected_method": "예시",
                "groups": [["커피숍", "도서관"], ["모임", "함께", "다른 사람"]],
                "exclusive_terms": ["혼자"],
                "model_answer": "예를 들어 비교적 쉬운 취미 생활이나 큰 노력이 필요하지 않은 과제를 할 때는 "
                                "커피숍이나 도서관에서 하거나 공부 모임을 만들어 다른 사람들과 함께 하는 것이 "
                                "효율적이다.(예시)",
            },
            "sentence2": {
                "label": "어려운 과제 문장", "expected_method": "비교와 대조",
                "groups": [["혼자", "단독", "홀로"], ["차분", "집중", "침착"]],
                "exclusive_terms": ["커피숍", "도서관", "모임"],
                "flow_terms": ["반면", "이와 달리", "반대로", "그러나"],
                "model_answer": "반면 지나치게 어렵거나 도전이 필요한 과제를 할 때는 충분히 연습하며 익숙해질 "
                                "때까지 혼자 집중하는 시간을 갖는 것이 효율적인데, 이는 쉬운 과제와 어려운 "
                                "과제에서 요구되는 학습 방법이 서로 다르다는 점을 보여준다.(비교와 대조)",
            },
        },
        "q3": {
            "total": 6.0,
            "scene1_terms": ["함께", "도서관", "경쾌", "리듬감", "친구들"],
            "A": {
                "label": "시각 요소(장면2)",
                "groups": [["혼자", "개인", "단독"], ["차분", "집중", "반복", "연습"]],
                "effect_terms": ["몰입", "집중", "익숙"],
                "model_answer": "조용한 개인 열람실이나 독서실에서 한 학생이 문제집을 여러 번 반복해서 풀며 "
                                "몰두하는 모습을 클로즈업으로 보여줌.",
                "model_effect": "클로즈업과 혼자 있는 구도로 몰입감을 강조하고, 반복 학습을 통해 낯선 과제에 "
                                "익숙해지려는 차분한 집중 상태를 드러낸다.",
            },
            "B": {
                "label": "청각 요소(장면2)",
                "groups": [["정적", "조용", "무음", "고요"]],
                "effect_terms": ["집중", "몰입", "차분"],
                "model_answer": "배경음악 없이 연필로 글씨 쓰는 소리나 시계 초침 소리만 조용히 들리게 함.",
                "model_effect": "정적에 가까운 소리로 외부 자극을 최소화하여 혼자만의 차분한 집중 환경임을 "
                                "부각한다.",
            },
        },
    },
    2: {
        "title": "세트 2. 정전기",
        "q1": {
            "total": 3.0,
            "items": [
                {
                    "id": "㉠", "label": "물의 상태에 비유", "max": 1.0, "mode": "proportional",
                    "groups": [["높은 곳"], ["고여 있는", "정지된", "머물러 있는", "고인"]],
                    "misconceptions": ["흐르는", "떨어지는", "새는"],
                    "model_answers": ["높은 곳에 고여 있는 물", "높은 곳에 정지된 물"],
                },
                {
                    "id": "㉡", "label": "전하의 상태", "max": 1.0, "mode": "any_group",
                    "groups": [["이동하지 않", "머물러 있", "정지 상태", "움직이지 않"]],
                    "misconceptions": ["전하가 없", "전하가 존재하지 않"],
                    "model_answers": ["전하가 이동하지 않고 머물러 있음"],
                },
                {
                    "id": "㉢", "label": "위험성", "max": 1.0, "mode": "independent_halves",
                    "groups": [["위험하지 않", "안전", "피해가 없"], ["전압은 높", "전압이 높", "전압은 매우 높"]],
                    "misconceptions": ["위험합니다", "위험하다", "위험함", "위험해요"],
                    "model_answers": ["전압은 매우 높지만 위험하지 않음"],
                },
            ],
        },
        "q2": {
            "total": 4.0,
            "sentence1": {
                "label": "정전기의 뜻 문장", "expected_method": "정의",
                "groups": [["정지 상태", "변화하지 않"]],
                "exclusive_terms": [],
                "model_answer": "정전기란 전하가 정지 상태로 있어 그 분포가 시간적으로 변화하지 않는 전기로, "
                                "'움직이지 아니하여 조용하다'는 뜻의 한자 '정(靜)'을 붙여 이름 지어졌다.(정의)",
            },
            "sentence2": {
                "label": "실생활 전기와의 차이 문장", "expected_method": "비교와 대조",
                "groups": [["흐르는 물", "고여 있는 물"], ["위험", "안전", "감전"]],
                "exclusive_terms": [],
                "flow_terms": ["이는", "이와 달리", "반면", "와 달리"],
                "model_answer": "이는 흐르는 물에 비유되는 실생활 전기와 달리 높은 곳에 고여 있는 물처럼 전하가 "
                                "이동하지 않고 머물러 있어, 전압은 매우 높지만 감전과 같은 위험은 없다는 차이가 "
                                "있다.(비교와 대조)",
            },
        },
        "q3": {
            "total": 6.0,
            "scene1_terms": ["폭포", "콸콸", "웅장", "역동적", "물레방아"],
            "A": {
                "label": "시각 요소(장면2)",
                "groups": [["고여", "정지", "머물러"], ["높은 곳"]],
                "effect_terms": ["이동하지 않", "전하"],
                "model_answer": "높은 절벽 위 저수지에 잔잔하게 고여 반짝이는 물을, 흘러내리지 않고 정지된 채로 "
                                "롱샷으로 보여줌.",
                "model_effect": "흐르지 않고 멈춰 있는 물의 이미지로 전하가 이동하지 않고 머물러 있는 정전기의 "
                                "성질을 나타내며, '높은 곳'이라는 설정으로 높은 전압을 은유적으로 드러낸다.",
            },
            "B": {
                "label": "청각 요소(장면2)",
                "groups": [["정적", "고요", "조용"]],
                "effect_terms": ["위험하지 않", "안전"],
                "model_answer": "배경음악 없이 고요한 정적 속에 이따금 물방울 떨어지는 소리만 들리게 함.",
                "model_effect": "장면1의 웅장한 물소리와 대비되는 정적을 통해, 전하가 이동하지 않아 실제로는 "
                                "위험하지 않은 정전기의 특성을 강조한다.",
            },
        },
    },
    3: {
        "title": "세트 3. 인공지능이 그린 그림",
        "q1": {
            "total": 3.0,
            "items": [
                {
                    "id": "㉠", "label": "올림픽 경기에 비유", "max": 0.75, "mode": "proportional",
                    "groups": [["로봇", "인공지능", "AI"], ["완벽", "실수 없이", "흠 없이"]],
                    "misconceptions": [],
                    "model_answers": ["로봇이 한 번의 실수 없이 완벽하게 해내는 피겨 스케이팅"],
                },
                {
                    "id": "㉡", "label": "예술로 볼 수 있는가(근거 포함)", "max": 1.5, "mode": "judgment",
                    "direction_terms": ["예술이 아니다", "예술로 보기 어렵다", "예술이라 할 수 없다"],
                    "direction_score": 0.5,
                    "reason_groups": [["감정", "정서"], ["철학", "이야기", "서사", "관점"]],
                    "reason_score": 1.0,
                    "misconceptions": ["예술이다"],
                    "model_answers": ["감정도 느끼지 못하고 독자적인 철학이나 이야기가 없으므로 예술이 아니다."],
                },
                {
                    "id": "㉢", "label": "예술로서의 가치", "max": 0.75, "mode": "any_group",
                    "groups": [["미술계 변화", "미술계에 영향"], ["예술의 범주 확장", "예술 개념을 넓힘", "범주를 확장"]],
                    "misconceptions": ["감동을 줌", "감동을 주다", "남다른 감동"],
                    "model_answers": ["기존 미술계에 변화를 가져왔다는 점", "예술의 범주를 확장할 수 있다는 점"],
                },
            ],
        },
        "q2": {
            "total": 4.0,
            "sentence1": {
                "label": "AI 작품 사례 문장", "expected_method": "예시",
                "groups": [["에드몽 드 벨라미"]],
                "exclusive_terms": [],
                "model_answer": "예를 들어 「에드몽 드 벨라미」라는 작품은 14~20세기 초상화 1만 5,000점을 "
                                "알고리즘으로 학습해 그려졌으며 뉴욕 크리스티 경매에서 43만 2,000달러에 "
                                "낙찰될 만큼 화제를 모았다.(예시)",
            },
            "sentence2": {
                "label": "인간 예술과의 차이 문장", "expected_method": "비교와 대조",
                "groups": [["감정", "철학", "경험", "관점"], ["예술로 보기 어렵", "예술이 아니"]],
                "exclusive_terms": [],
                "flow_terms": ["그러나", "반면", "이와 달리"],
                "model_answer": "그러나 인간의 예술 작품에는 작가의 경험과 관점, 감정이 담겨 감상자에게 감동을 "
                                "주는 반면, 인공 지능은 감정이나 독자적인 철학이 없어 예술로 보기 어렵다는 점에서 "
                                "차이가 있다.(비교와 대조)",
            },
        },
        "q3": {
            "total": 6.0,
            "scene1_terms": ["로봇", "완벽", "메트로놈", "기계음", "정형화"],
            "A": {
                "label": "시각 요소(장면2)",
                "groups": [["경험", "관점", "감정", "환경"]],
                "effect_terms": ["감정", "철학", "경험"],
                "model_answer": "한 화가가 캔버스 앞에서 여러 번 지우고 고쳐 그리며, 자신의 과거 경험이 담긴 "
                                "낡은 사진들을 곁눈질로 바라보다 눈시울을 붉히는 모습을 클로즈업으로 보여줌.",
                "model_effect": "반복된 수정과 개인적 사진이라는 소재로 작가의 삶의 경험과 관점이 작품에 "
                                "녹아드는 과정을 드러내고, 감정이 담긴 창작임을 부각한다.",
            },
            "B": {
                "label": "청각 요소(장면2)",
                "groups": [["선율", "감정을 담은", "숨소리", "자연스러운"]],
                "effect_terms": ["감동", "울림"],
                "model_answer": "잔잔하고 감정을 담은 피아노 선율과 함께, 화가의 옅은 숨소리나 붓이 캔버스에 "
                                "스치는 소리를 자연스럽게 살려 들려줌.",
                "model_effect": "장면1의 기계적인 메트로놈 소리와 대비되는 인간적인 선율과 숨소리로, 감정이 "
                                "실린 창작 행위가 감상자에게 울림을 준다는 내용을 전달한다.",
            },
        },
    },
}

METHOD_MARKERS = {
    "정의": ["란 ", "라고 한다", "을 말한다", "를 말한다", "라는 뜻이다"],
    "예시": ["예를 들어", "예로는", "와 같이", "와 같은"],
    "인과": ["때문에", "므로", "그 결과", "로 인해"],
    "비교와 대조": ["반면", "와 달리", "이지만", "에 비해", "반대로"],
}

METHOD_OPTIONS = ["정의", "예시", "인과", "비교와 대조", "분류와 구분", "분석"]


# =========================================================
# 2. 채점 엔진
# =========================================================

def _has_any(text, terms):
    return any(t in text for t in terms)


def _matched_groups(text, groups):
    return [g for g in groups if any(t in text for t in g)]


def grade_q1_item(answer, item):
    """서논술형1(빈칸형) 개별 항목 채점"""
    answer = (answer or "").strip()
    max_score = item["max"]
    out = {"id": item["id"], "label": item["label"], "max": max_score, "score": 0.0,
           "notes": [], "model_answers": item.get("model_answers", [])}
    if not answer:
        out["notes"].append("미작성")
        return out

    # 4. 오개념 방지: 다른 개념의 표현이 섞이면 즉시 0점
    mis = [t for t in item.get("misconceptions", []) if t in answer]
    if mis:
        out["score"] = 0.0
        out["notes"].append(f"오개념 표현 감지({'/'.join(mis)}) → 0점 처리")
        return out

    mode = item["mode"]

    if mode == "proportional":
        groups = item["groups"]
        matched = _matched_groups(answer, groups)
        if groups and len(matched) == len(groups):
            out["score"] = max_score
        elif matched:
            out["score"] = round(max_score / 2, 2)
            out["notes"].append(f"일부 핵심 요소만 포함({len(matched)}/{len(groups)}) → 절반 점수")
        else:
            out["notes"].append("핵심 개념 미포함")

    elif mode == "any_group":
        # 1. 용어 없이 의미만 담겨도 인정 (여러 group 중 하나만 맞아도 만점)
        groups = item["groups"]
        matched = _matched_groups(answer, groups)
        out["score"] = max_score if matched else 0.0
        if not matched:
            out["notes"].append("핵심 개념 미포함")

    elif mode == "tiered":
        # 1. 정확한 용어가 없어도 의미(풀어쓰기)로 답하면 부분 인정
        if _has_any(answer, item["exact"]):
            out["score"] = max_score
        else:
            para_matched = _matched_groups(answer, item["paraphrase_groups"])
            if para_matched:
                out["score"] = round(max_score * (2 / 3), 2)
                out["notes"].append("용어 없이 의미로 풀어씀 → 부분 인정")
            else:
                out["notes"].append("정답 개념 미확인")

    elif mode == "independent_halves":
        groups = item["groups"]
        unit = max_score / len(groups)
        matched_n = sum(1 for g in groups if any(t in answer for t in g))
        out["score"] = round(unit * matched_n, 2)
        if matched_n < len(groups):
            out["notes"].append(f"핵심 요소 {matched_n}/{len(groups)}개만 포함")

    elif mode == "judgment":
        # 5. 결론 방향 확인 + 근거(의미) 확인을 분리 채점
        d_ok = _has_any(answer, item["direction_terms"])
        r_matched = _matched_groups(answer, item["reason_groups"])
        score = (item["direction_score"] if d_ok else 0) + (item["reason_score"] if r_matched else 0)
        out["score"] = round(score, 2)
        if not d_ok:
            out["notes"].append("결론 방향('예술이 아니다')이 명확히 드러나지 않음 → 판단 점수 0")
        if not r_matched:
            out["notes"].append("근거(감정/철학 등)가 확인되지 않음 → 근거 점수 0")

    return out


def grade_sentence(text, chosen_method, cfg, other_exclusive=None):
    """서논술형2 문장 1개 채점 (내용 1.0 + 방법 명칭 0.5 만점 1.5)"""
    out = {"score": 0.0, "max": 1.5, "notes": [], "detected_methods": []}
    text = (text or "").strip()
    if not text:
        out["notes"].append("미작성")
        return out

    groups = cfg["groups"]
    matched = _matched_groups(text, groups)
    content_full = bool(groups) and len(matched) == len(groups)
    content_score = 1.0 if content_full else (0.5 if matched else 0.0)
    if not matched:
        out["notes"].append("핵심 내용 미포함")
    elif not content_full:
        out["notes"].append("핵심 내용 일부만 포함")

    # 4. 오개념 방지: 반대 상황의 개념이 섞이면 내용 점수 0
    if other_exclusive and any(t in text for t in other_exclusive):
        content_score = 0.0
        out["notes"].append("다른 상황(반대 조건)의 개념이 혼입됨 → 내용 점수 0")

    # 2. 선택한 방법의 특성이 실제로 드러나는지 확인
    detected = [m for m, marks in METHOD_MARKERS.items() if any(k in text for k in marks)]
    out["detected_methods"] = detected
    label_score = 0.0
    if chosen_method in detected:
        label_score = 0.5
    elif not detected and chosen_method == cfg.get("expected_method"):
        label_score = 0.3
        out["notes"].append("명시적 연결어는 없으나 문맥상 방법이 타당하여 부분 인정")
    else:
        out["notes"].append(f"선택한 설명 방법('{chosen_method}')의 특성이 문장에 드러나지 않음 → 명칭 점수 0")

    out["score"] = round(content_score + label_score, 2)
    return out


def grade_q2(sent1, method1, sent2, method2, cfg):
    r1 = grade_sentence(sent1, method1, cfg["sentence1"], cfg["sentence1"].get("exclusive_terms"))
    r2 = grade_sentence(sent2, method2, cfg["sentence2"], cfg["sentence2"].get("exclusive_terms"))

    flow_score = 0.0
    flow_notes = []
    if (sent2 or "").strip():
        if _has_any(sent2, cfg["sentence2"].get("flow_terms", [])):
            flow_score = 1.0
        else:
            flow_notes.append("연결어 없음 → 논리적 흐름 점수 0 (표 답안 단순 재배열로 의심됨)")

    method_diff_ok = bool(method1) and bool(method2) and (method1 != method2)
    if not method_diff_ok:
        flow_notes.append("두 문장의 설명 방법이 동일하거나 미선택됨 → 조건 위반(서로 다른 방법 필요)")

    total = r1["score"] + r2["score"] + flow_score
    return {"sentence1": r1, "sentence2": r2, "flow_score": flow_score, "flow_notes": flow_notes,
            "method_diff_ok": method_diff_ok, "total": round(total, 2), "max": cfg["total"]}


def grade_scene(text, effect, cfg_side, scene1_terms):
    """서논술형3의 요소(A 또는 B) 채점: 요소 타당성 1.5 + 효과서술 1.5"""
    out = {"element_score": 0.0, "effect_score": 0.0, "notes": []}
    text = (text or "").strip()
    effect = (effect or "").strip()
    if not text and not effect:
        out["notes"].append("미작성")
        return out

    groups = cfg_side["groups"]
    matched = _matched_groups(text, groups)
    base = 1.0 if (groups and len(matched) == len(groups)) else (0.5 if matched else 0.0)
    if not matched:
        out["notes"].append("핵심 요소 미포함")
    elif base < 1.0:
        out["notes"].append("핵심 요소 일부만 포함")

    # 4. 오개념 방지: 장면1 요소를 그대로 재사용하면 대비 점수 0
    contrast_fail = [t for t in scene1_terms if t in text]
    if contrast_fail:
        out["notes"].append(f"장면1 요소 재사용({'/'.join(contrast_fail)}) → 대비 명확성 점수 0")
        bonus = 0.0
    else:
        bonus = 0.5 if base > 0 else 0.0
    out["element_score"] = round(base + bonus, 2)

    eff_matched = _has_any(effect, cfg_side.get("effect_terms", []))
    e_score = 0.0
    if eff_matched:
        e_score += 1.0
    else:
        out["notes"].append("효과 서술에 지문 핵심어 연결이 확인되지 않음")
    if len(effect) >= 15:
        e_score += 0.5
    elif effect:
        out["notes"].append("효과 서술이 짧음(15자 이상 권장) → 완성도 점수 미부여")
    out["effect_score"] = round(e_score, 2)
    return out


def grade_q3(text_a, effect_a, text_b, effect_b, cfg):
    a = grade_scene(text_a, effect_a, cfg["A"], cfg["scene1_terms"])
    b = grade_scene(text_b, effect_b, cfg["B"], cfg["scene1_terms"])
    total = a["element_score"] + a["effect_score"] + b["element_score"] + b["effect_score"]
    return {"A": a, "B": b, "total": round(total, 2), "max": cfg["total"]}


# =========================================================
# 3. Streamlit UI
# =========================================================

st.set_page_config(page_title="서논술형 자동채점 보조 도구", layout="wide")
st.title("📝 2회고사 서논술형 자동 채점 보조 도구")
st.info(
    "이 도구는 채점 **보조** 용도입니다. 빈칸형·명칭판정 문항은 규칙 기반으로 신뢰도가 높지만, "
    "서논술형 3(시각/청각 요소)의 창의적 서술은 자동 점수를 참고용 추천치로 보고 "
    "최종 확정 전 교사 확인을 권장합니다.",
    icon="ℹ️",
)

set_id = st.sidebar.selectbox("세트 선택", options=list(SETS.keys()), format_func=lambda k: SETS[k]["title"])
cfg = SETS[set_id]
q_choice = st.sidebar.radio("문항 선택", ["서논술형 1 (빈칸)", "서논술형 2 (설명문장)", "서논술형 3 (영상기획)"])

st.header(cfg["title"])

# ---------- 서논술형 1 ----------
if q_choice.startswith("서논술형 1"):
    st.subheader("서논술형 1 — 표 빈칸 채우기")
    answers = {}
    for item in cfg["q1"]["items"]:
        answers[item["id"]] = st.text_area(
            f"{item['id']}  ({item['label']}) — 학생 답안", key=f"q1_{set_id}_{item['id']}", height=80
        )

    if st.button("채점하기", key=f"grade_q1_{set_id}"):
        rows = [grade_q1_item(answers[item["id"]], item) for item in cfg["q1"]["items"]]
        total = sum(r["score"] for r in rows)
        st.success(f"총점: {total} / {cfg['q1']['total']}점")
        for r in rows:
            with st.expander(f"{r['id']} — {r['score']} / {r['max']}점", expanded=True):
                if r["notes"]:
                    for n in r["notes"]:
                        st.write("⚠️ " + n)
                else:
                    st.write("✅ 감점 요소 없음")
                if r["model_answers"]:
                    st.markdown("**인정 가능한 모범 답안(선택지별):**")
                    for m in r["model_answers"]:
                        st.write("- " + m)

# ---------- 서논술형 2 ----------
elif q_choice.startswith("서논술형 2"):
    st.subheader("서논술형 2 — 설명 방법을 활용한 문장 쓰기")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**(1) {cfg['q2']['sentence1']['label']}**")
        sent1 = st.text_area("문장 (1)", key=f"s1_{set_id}", height=100)
        method1 = st.selectbox("이 문장에서 사용한 설명 방법", METHOD_OPTIONS, key=f"m1_{set_id}")
    with col2:
        st.markdown(f"**(2) {cfg['q2']['sentence2']['label']}**")
        sent2 = st.text_area("문장 (2)", key=f"s2_{set_id}", height=100)
        method2 = st.selectbox(
            "이 문장에서 사용한 설명 방법", METHOD_OPTIONS, key=f"m2_{set_id}",
            index=METHOD_OPTIONS.index("비교와 대조"),
        )

    if st.button("채점하기", key=f"grade_q2_{set_id}"):
        result = grade_q2(sent1, method1, sent2, method2, cfg["q2"])
        st.success(f"총점: {result['total']} / {result['max']}점")

        c1, c2 = st.columns(2)
        for col, key, label in [(c1, "sentence1", "(1)"), (c2, "sentence2", "(2)")]:
            r = result[key]
            with col:
                st.markdown(f"**문장 {label}: {r['score']} / {r['max']}점**")
                if r["detected_methods"]:
                    st.caption(f"문장에서 감지된 설명 방법 표지: {', '.join(r['detected_methods'])}")
                for n in r["notes"]:
                    st.write("⚠️ " + n)

        st.markdown(f"**논리적 흐름 점수: {result['flow_score']} / 1.0점**")
        for n in result["flow_notes"]:
            st.write("⚠️ " + n)
        if not result["flow_notes"]:
            st.write("✅ 연결어 확인, 서로 다른 설명 방법 사용 확인")

        with st.expander("모범 답안 보기"):
            st.write("(1) " + cfg["q2"]["sentence1"]["model_answer"])
            st.write("(2) " + cfg["q2"]["sentence2"]["model_answer"])

# ---------- 서논술형 3 ----------
else:
    st.subheader("서논술형 3 — 영상 기획안 (시각/청각 요소 및 효과)")
    st.caption("장면1과 대비되는 특성이 드러나야 하며, 효과 서술에는 지문 근거가 포함되어야 합니다.")

    st.markdown(f"**(1) {cfg['q3']['A']['label']}**")
    text_a = st.text_area("시각 요소(Ⓐ)", key=f"a_{set_id}", height=90)
    effect_a = st.text_area("시각 요소(Ⓐ)의 효과", key=f"ae_{set_id}", height=70)

    st.markdown(f"**(2) {cfg['q3']['B']['label']}**")
    text_b = st.text_area("청각 요소(Ⓑ)", key=f"b_{set_id}", height=90)
    effect_b = st.text_area("청각 요소(Ⓑ)의 효과", key=f"be_{set_id}", height=70)

    if st.button("채점하기", key=f"grade_q3_{set_id}"):
        result = grade_q3(text_a, effect_a, text_b, effect_b, cfg["q3"])
        st.success(f"총점(참고용 추천 점수): {result['total']} / {result['max']}점")
        st.warning("서논술형 3은 자유 서술 문항이므로 아래 점수는 참고용이며, 최종 점수는 교사가 확인해 주세요.")

        for label, key in [("시각 요소(Ⓐ)", "A"), ("청각 요소(Ⓑ)", "B")]:
            r = result[key]
            st.markdown(
                f"**{label}** — 요소 타당성 {r['element_score']}/1.5점, "
                f"효과 서술 {r['effect_score']}/1.5점"
            )
            for n in r["notes"]:
                st.write("⚠️ " + n)
            if not r["notes"]:
                st.write("✅ 감점 요소 없음")

        with st.expander("모범 답안 보기"):
            st.write("**시각 요소(Ⓐ):** " + cfg["q3"]["A"]["model_answer"])
            st.write("**시각 요소 효과:** " + cfg["q3"]["A"]["model_effect"])
            st.write("**청각 요소(Ⓑ):** " + cfg["q3"]["B"]["model_answer"])
            st.write("**청각 요소 효과:** " + cfg["q3"]["B"]["model_effect"])
