# -*- coding: utf-8 -*-
"""
スコアリングロジック
"""

from questions import BASIC_QUESTIONS, COMPARISON_QUESTIONS, COGNITIVE_TYPES

# 複合パターン定義（キーはアルファベット順でソート）
COMPOSITE_PATTERNS = {
    ("auditory", "logical"): "論理的コミュニケーター",
    ("auditory", "narrative"): "言語ストーリーテラー",
    ("auditory", "rhythm"): "オーディオプロセッサー",
    ("auditory", "visual"): "マルチモーダル記憶型",
    ("logical", "narrative"): "戦略的語り手",
    ("logical", "rhythm"): "論理的リズム型",
    ("logical", "spatial"): "構造設計型",
    ("logical", "visual"): "視覚的構造化思考",
    ("narrative", "rhythm"): "リズミカルストーリーテラー",
    ("narrative", "spatial"): "空間ナラティブ型",
    ("narrative", "visual"): "ビジュアルストーリーテラー",
    ("rhythm", "spatial"): "リズム空間型",
    ("rhythm", "visual"): "視聴覚統合型",
    ("spatial", "visual"): "視覚空間マスター",
    ("auditory", "spatial"): "空間言語統合型",
}

def calculate_basic_scores(answers):
    """
    基本質問（1-60）のスコアを計算

    Args:
        answers: {question_id: score} の辞書

    Returns:
        各タイプのスコア辞書
    """
    scores = {
        "visual": 0,
        "spatial": 0,
        "narrative": 0,
        "logical": 0,
        "auditory": 0,
        "rhythm": 0
    }

    for question in BASIC_QUESTIONS:
        q_id = question["id"]
        q_type = question["type"]
        if q_id in answers:
            scores[q_type] += answers[q_id]

    return scores

def calculate_comparison_scores(answers):
    """
    比較質問（61-66）のスコア調整を計算

    選択肢と加減点:
    1 = 完全に右側  → 左タイプ -2点、右タイプ +2点
    2 = やや右側    → 左タイプ -1点、右タイプ +1点
    3 = どちらとも  → 加減なし
    4 = やや左側    → 左タイプ +1点、右タイプ -1点
    5 = 完全に左側  → 左タイプ +2点、右タイプ -2点

    Args:
        answers: {question_id: score} の辞書

    Returns:
        各タイプの調整スコア辞書
    """
    adjustments = {
        "visual": 0,
        "spatial": 0,
        "narrative": 0,
        "logical": 0,
        "auditory": 0,
        "rhythm": 0
    }

    for question in COMPARISON_QUESTIONS:
        q_id = question["id"]
        if q_id not in answers:
            continue

        score = answers[q_id]
        left_type = question["left_type"]
        right_type = question["right_type"]

        # スコアに基づいて加減点を計算
        if score == 1:  # 完全に右側
            adjustments[left_type] -= 2
            adjustments[right_type] += 2
        elif score == 2:  # やや右側
            adjustments[left_type] -= 1
            adjustments[right_type] += 1
        elif score == 3:  # どちらとも
            pass  # 加減なし
        elif score == 4:  # やや左側
            adjustments[left_type] += 1
            adjustments[right_type] -= 1
        elif score == 5:  # 完全に左側
            adjustments[left_type] += 2
            adjustments[right_type] -= 2

    return adjustments

def calculate_total_scores(answers):
    """
    全質問のスコアを計算（基本 + 比較調整）

    Args:
        answers: {question_id: score} の辞書

    Returns:
        各タイプの最終スコア辞書（生スコア）
    """
    basic_scores = calculate_basic_scores(answers)
    comparison_adjustments = calculate_comparison_scores(answers)

    total_scores = {}
    for ctype in basic_scores:
        total_scores[ctype] = basic_scores[ctype] + comparison_adjustments[ctype]

    return total_scores

def normalize_scores(raw_scores):
    """
    スコアを100点満点に正規化

    生スコア範囲: 38〜62点（基本50±比較12）
    正規化: (得点 / 62) × 100

    Args:
        raw_scores: 生スコア辞書

    Returns:
        正規化されたスコア辞書（0-100）
    """
    normalized = {}
    for ctype, score in raw_scores.items():
        # 最大値62で正規化
        normalized[ctype] = round((score / 62.0) * 100, 1)

    return normalized

def get_top_types(scores, n=3):
    """
    上位Nタイプを取得

    Args:
        scores: スコア辞書
        n: 取得する数

    Returns:
        [(type_key, type_name, score), ...] のリスト
    """
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_types = []
    for i in range(min(n, len(sorted_scores))):
        type_key = sorted_scores[i][0]
        type_name = COGNITIVE_TYPES[type_key]
        score = sorted_scores[i][1]
        top_types.append((type_key, type_name, score))

    return top_types

def get_composite_type(top_types):
    """
    複合タイプを判定

    Args:
        top_types: get_top_types()の結果

    Returns:
        複合タイプ名（文字列）、なければNone
    """
    if len(top_types) < 2:
        return None

    # 上位2タイプのキーを取得
    type1 = top_types[0][0]
    type2 = top_types[1][0]

    # 順序を問わず検索
    pattern_key = tuple(sorted([type1, type2]))

    if pattern_key in COMPOSITE_PATTERNS:
        return COMPOSITE_PATTERNS[pattern_key]

    return None

def get_score_level(score):
    """
    スコアレベルを判定

    Args:
        score: 正規化されたスコア（0-100）

    Returns:
        レベル文字列
    """
    if score >= 72.6:  # 45/62 * 100
        return "非常に高い"
    elif score >= 64.5:  # 40/62 * 100
        return "高い"
    elif score >= 48.4:  # 30/62 * 100
        return "中程度"
    elif score >= 32.3:  # 20/62 * 100
        return "低い"
    else:
        return "非常に低い"

def analyze_results(answers):
    """
    テスト結果を総合的に分析

    Args:
        answers: {question_id: score} の辞書

    Returns:
        分析結果の辞書
    """
    raw_scores = calculate_total_scores(answers)
    normalized_scores = normalize_scores(raw_scores)
    top_types = get_top_types(normalized_scores, n=3)
    composite_type = get_composite_type(top_types)

    # 各タイプのレベルを判定
    score_levels = {}
    for ctype, score in normalized_scores.items():
        score_levels[ctype] = get_score_level(score)

    return {
        "raw_scores": raw_scores,
        "normalized_scores": normalized_scores,
        "top_types": top_types,
        "composite_type": composite_type,
        "score_levels": score_levels
    }
