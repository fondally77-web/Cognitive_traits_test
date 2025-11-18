# -*- coding: utf-8 -*-
"""
履歴管理機能
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional

HISTORY_FILE = "test_history.json"

def load_history() -> List[Dict]:
    """
    履歴ファイルを読み込む

    Returns:
        履歴のリスト
    """
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"履歴読み込みエラー: {e}")
        return []

def save_history(history: List[Dict]) -> bool:
    """
    履歴をファイルに保存

    Args:
        history: 履歴のリスト

    Returns:
        成功したかどうか
    """
    try:
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"履歴保存エラー: {e}")
        return False

def add_test_result(
    answers: Dict[int, int],
    results: Dict,
    memo: str = ""
) -> bool:
    """
    新しいテスト結果を履歴に追加

    Args:
        answers: 回答データ
        results: 分析結果
        memo: メモ（オプション）

    Returns:
        成功したかどうか
    """
    history = load_history()

    # 新しい履歴エントリを作成
    entry = {
        "id": _generate_id(),
        "timestamp": datetime.now().isoformat(),
        "memo": memo,
        "answers": answers,
        "results": {
            "normalized_scores": results["normalized_scores"],
            "top_types": [
                {"key": t[0], "name": t[1], "score": t[2]}
                for t in results["top_types"]
            ],
            "composite_type": results["composite_type"],
            "score_levels": results["score_levels"]
        }
    }

    history.append(entry)
    return save_history(history)

def get_history_summary() -> List[Dict]:
    """
    履歴のサマリー情報を取得

    Returns:
        サマリー情報のリスト
    """
    history = load_history()
    summaries = []

    for entry in history:
        summary = {
            "id": entry["id"],
            "timestamp": entry["timestamp"],
            "datetime": datetime.fromisoformat(entry["timestamp"]),
            "memo": entry.get("memo", ""),
            "top_type": entry["results"]["top_types"][0]["name"],
            "top_score": entry["results"]["top_types"][0]["score"],
            "composite_type": entry["results"].get("composite_type", "なし")
        }
        summaries.append(summary)

    # 新しい順にソート
    summaries.sort(key=lambda x: x["datetime"], reverse=True)
    return summaries

def get_test_result(test_id: str) -> Optional[Dict]:
    """
    特定のテスト結果を取得

    Args:
        test_id: テストID

    Returns:
        テスト結果、見つからない場合はNone
    """
    history = load_history()
    for entry in history:
        if entry["id"] == test_id:
            return entry
    return None

def delete_test_result(test_id: str) -> bool:
    """
    特定のテスト結果を削除

    Args:
        test_id: テストID

    Returns:
        成功したかどうか
    """
    history = load_history()
    history = [entry for entry in history if entry["id"] != test_id]
    return save_history(history)

def update_test_memo(test_id: str, memo: str) -> bool:
    """
    テストのメモを更新

    Args:
        test_id: テストID
        memo: 新しいメモ

    Returns:
        成功したかどうか
    """
    history = load_history()
    for entry in history:
        if entry["id"] == test_id:
            entry["memo"] = memo
            return save_history(history)
    return False

def get_score_trends(limit: int = 10) -> Dict:
    """
    スコアの推移データを取得

    Args:
        limit: 取得する履歴の数（最新からN件）

    Returns:
        推移データ
    """
    history = load_history()

    # 日時順にソート
    history.sort(key=lambda x: x["timestamp"])

    # 最新N件を取得
    recent_history = history[-limit:] if len(history) > limit else history

    trends = {
        "timestamps": [],
        "dates": [],
        "visual": [],
        "spatial": [],
        "narrative": [],
        "logical": [],
        "auditory": [],
        "rhythm": []
    }

    for entry in recent_history:
        dt = datetime.fromisoformat(entry["timestamp"])
        trends["timestamps"].append(entry["timestamp"])
        trends["dates"].append(dt.strftime("%Y-%m-%d %H:%M"))

        scores = entry["results"]["normalized_scores"]
        trends["visual"].append(scores.get("visual", 0))
        trends["spatial"].append(scores.get("spatial", 0))
        trends["narrative"].append(scores.get("narrative", 0))
        trends["logical"].append(scores.get("logical", 0))
        trends["auditory"].append(scores.get("auditory", 0))
        trends["rhythm"].append(scores.get("rhythm", 0))

    return trends

def get_comparison_data(test_ids: List[str]) -> Dict:
    """
    複数のテスト結果を比較用に取得

    Args:
        test_ids: 比較するテストIDのリスト

    Returns:
        比較データ
    """
    history = load_history()
    comparison = {
        "tests": [],
        "scores": {}
    }

    for test_id in test_ids:
        for entry in history:
            if entry["id"] == test_id:
                dt = datetime.fromisoformat(entry["timestamp"])
                test_info = {
                    "id": test_id,
                    "date": dt.strftime("%Y-%m-%d"),
                    "memo": entry.get("memo", "")
                }
                comparison["tests"].append(test_info)

                # スコアデータを追加
                for type_key, score in entry["results"]["normalized_scores"].items():
                    if type_key not in comparison["scores"]:
                        comparison["scores"][type_key] = []
                    comparison["scores"][type_key].append(score)
                break

    return comparison

def _generate_id() -> str:
    """
    ユニークなIDを生成

    Returns:
        ID文字列
    """
    import uuid
    return str(uuid.uuid4())[:8]
