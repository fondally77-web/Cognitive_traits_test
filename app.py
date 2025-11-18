# -*- coding: utf-8 -*-
"""
認知特性テストアプリケーション
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime
from questions import (
    COGNITIVE_TYPES, BASIC_QUESTIONS, COMPARISON_QUESTIONS,
    get_all_questions, is_comparison_question
)
from scoring import analyze_results
from descriptions import (
    get_type_description, get_composite_description, get_score_comment
)
from history import (
    add_test_result, get_history_summary, get_test_result,
    delete_test_result, update_test_memo, get_score_trends,
    get_comparison_data
)

# ページ設定
st.set_page_config(
    page_title="認知特性テスト",
    page_icon="🧠",
    layout="wide"
)

# セッション状態の初期化
if 'answers' not in st.session_state:
    st.session_state.answers = {}
if 'current_question' not in st.session_state:
    st.session_state.current_question = 1
if 'test_completed' not in st.session_state:
    st.session_state.test_completed = False
if 'page' not in st.session_state:
    st.session_state.page = "test"
if 'selected_history_id' not in st.session_state:
    st.session_state.selected_history_id = None
if 'test_memo' not in st.session_state:
    st.session_state.test_memo = ""
if 'history_saved' not in st.session_state:
    st.session_state.history_saved = False

def render_header():
    """ヘッダーを表示"""
    st.title("🧠 認知特性テスト")
    st.markdown("---")

def render_question_page():
    """質問ページを表示"""
    current_q_id = st.session_state.current_question
    all_questions = get_all_questions()
    total_questions = len(all_questions)

    # 進捗バー
    progress = (current_q_id - 1) / total_questions
    st.progress(progress)
    st.write(f"質問 {current_q_id} / {total_questions}")
    st.markdown("---")

    # 現在の質問を取得
    question = all_questions[current_q_id - 1]

    # 質問の表示
    if is_comparison_question(question["id"]):
        # 比較質問
        st.subheader(f"Q{question['id']}. {question['text']}")
        st.markdown("### どちらがより当てはまりますか？")

        col1, col2 = st.columns(2)
        with col1:
            st.info(f"**A:** {question['left']}")
        with col2:
            st.info(f"**B:** {question['right']}")

        # 5段階選択
        options = {
            1: "完全にB",
            2: "ややB",
            3: "どちらとも言えない",
            4: "ややA",
            5: "完全にA"
        }

        # 以前の回答を取得
        previous_answer = st.session_state.answers.get(question["id"], 3)

        answer = st.radio(
            "選択してください:",
            options=[1, 2, 3, 4, 5],
            format_func=lambda x: options[x],
            index=[1, 2, 3, 4, 5].index(previous_answer),
            horizontal=True,
            key=f"q_{question['id']}"
        )

    else:
        # 基本質問
        st.subheader(f"Q{question['id']}. {question['text']}")

        # 5段階選択
        options = {
            1: "全く当てはまらない",
            2: "あまり当てはまらない",
            3: "どちらともいえない",
            4: "やや当てはまる",
            5: "非常に当てはまる"
        }

        # 以前の回答を取得
        previous_answer = st.session_state.answers.get(question["id"], 3)

        answer = st.radio(
            "当てはまる度合いを選択してください:",
            options=[1, 2, 3, 4, 5],
            format_func=lambda x: options[x],
            index=[1, 2, 3, 4, 5].index(previous_answer),
            horizontal=True,
            key=f"q_{question['id']}"
        )

    # 回答を保存
    st.session_state.answers[question["id"]] = answer

    # ナビゲーションボタン
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])

    with col1:
        if current_q_id > 1:
            if st.button("← 前の質問"):
                st.session_state.current_question -= 1
                st.rerun()

    with col3:
        if current_q_id < total_questions:
            if st.button("次の質問 →"):
                st.session_state.current_question += 1
                st.rerun()
        else:
            if st.button("結果を見る 🎯", type="primary"):
                st.session_state.test_completed = True
                st.rerun()

def create_radar_chart(scores):
    """レーダーチャートを作成"""
    types = list(COGNITIVE_TYPES.values())
    values = [scores[key] for key in COGNITIVE_TYPES.keys()]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=types,
        fill='toself',
        name='スコア',
        line=dict(color='rgb(99, 110, 250)', width=2),
        fillcolor='rgba(99, 110, 250, 0.3)'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=False,
        height=500,
        title={
            'text': '認知特性レーダーチャート',
            'x': 0.5,
            'xanchor': 'center'
        }
    )

    return fig

def create_bar_chart(scores, top_types):
    """棒グラフを作成"""
    # スコアを降順にソート
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    types = [COGNITIVE_TYPES[key] for key, _ in sorted_scores]
    values = [score for _, score in sorted_scores]

    # 上位3タイプのキーを取得
    top_type_keys = [t[0] for t in top_types]

    # 色を設定（上位3つは強調）
    colors = ['rgb(99, 110, 250)' if key in top_type_keys else 'rgb(200, 200, 200)'
              for key, _ in sorted_scores]

    fig = go.Figure(data=[
        go.Bar(
            x=types,
            y=values,
            marker_color=colors,
            text=values,
            texttemplate='%{text:.1f}',
            textposition='outside'
        )
    ])

    fig.update_layout(
        title={
            'text': 'タイプ別スコア（100点満点）',
            'x': 0.5,
            'xanchor': 'center'
        },
        yaxis=dict(range=[0, 100]),
        height=400,
        showlegend=False
    )

    return fig

def render_results_page():
    """結果ページを表示"""
    st.header("📊 あなたの認知特性テスト結果")
    st.markdown("---")

    # 結果を分析
    results = analyze_results(st.session_state.answers)
    normalized_scores = results["normalized_scores"]
    top_types = results["top_types"]
    composite_type = results["composite_type"]
    score_levels = results["score_levels"]

    # 上位3タイプを表示
    st.subheader("🏆 あなたの上位3タイプ")
    cols = st.columns(3)
    medals = ["🥇", "🥈", "🥉"]

    for i, (col, (type_key, type_name, score)) in enumerate(zip(cols, top_types)):
        with col:
            st.metric(
                label=f"{medals[i]} {type_name}",
                value=f"{score:.1f}点"
            )

    st.markdown("---")

    # 複合タイプの表示
    if composite_type:
        st.subheader("✨ あなたの複合タイプ")
        st.success(f"### {composite_type}")

        composite_desc = get_composite_description(composite_type)
        if composite_desc:
            st.write(f"**説明:** {composite_desc.get('description', '')}")

            with st.expander("💡 複合タイプの詳細"):
                st.write("**特徴:**")
                for char in composite_desc.get('characteristics', []):
                    st.write(f"- {char}")

                st.write("**向いている分野:**")
                for field in composite_desc.get('suitable_fields', []):
                    st.write(f"- {field}")

        st.markdown("---")

    # グラフ表示
    col1, col2 = st.columns(2)

    with col1:
        radar_fig = create_radar_chart(normalized_scores)
        st.plotly_chart(radar_fig, use_container_width=True)

    with col2:
        bar_fig = create_bar_chart(normalized_scores, top_types)
        st.plotly_chart(bar_fig, use_container_width=True)

    st.markdown("---")

    # 各タイプの詳細説明
    st.subheader("📖 各タイプの詳細分析")

    for type_key, type_name in COGNITIVE_TYPES.items():
        score = normalized_scores[type_key]
        level = score_levels[type_key]

        with st.expander(f"{type_name} - {score:.1f}点 ({level})"):
            type_desc = get_type_description(type_key)

            # スコアレベルコメント
            st.info(get_score_comment(level))

            # タイプの説明
            st.write(f"**概要:** {type_desc.get('summary', '')}")

            col1, col2 = st.columns(2)

            with col1:
                st.write("**特徴:**")
                for char in type_desc.get('characteristics', []):
                    st.write(f"- {char}")

                st.write("**強み:**")
                for strength in type_desc.get('strengths', []):
                    st.write(f"- {strength}")

            with col2:
                st.write("**学習方法:**")
                for method in type_desc.get('learning_methods', []):
                    st.write(f"- {method}")

                st.write("**仕事スタイル:**")
                for style in type_desc.get('work_style', []):
                    st.write(f"- {style}")

            st.write("**開発アドバイス:**")
            for tip in type_desc.get('development_tips', []):
                st.write(f"- {tip}")

    st.markdown("---")

    # エクスポート機能
    st.subheader("💾 結果のエクスポート")
    col1, col2, col3 = st.columns(3)

    with col1:
        # レーダーチャートのPNG出力
        if st.button("レーダーチャートをPNG保存"):
            try:
                radar_fig.write_image("radar_chart.png", width=800, height=600)
                with open("radar_chart.png", "rb") as f:
                    st.download_button(
                        label="📥 レーダーチャートをダウンロード",
                        data=f,
                        file_name="cognitive_test_radar.png",
                        mime="image/png"
                    )
            except Exception as e:
                st.error(f"エクスポートエラー: {str(e)}")

    with col2:
        # 棒グラフのPNG出力
        if st.button("棒グラフをPNG保存"):
            try:
                bar_fig.write_image("bar_chart.png", width=800, height=600)
                with open("bar_chart.png", "rb") as f:
                    st.download_button(
                        label="📥 棒グラフをダウンロード",
                        data=f,
                        file_name="cognitive_test_bar.png",
                        mime="image/png"
                    )
            except Exception as e:
                st.error(f"エクスポートエラー: {str(e)}")

    with col3:
        # データCSV出力
        if st.button("結果データをCSV保存"):
            df = pd.DataFrame({
                'タイプ': [COGNITIVE_TYPES[k] for k in normalized_scores.keys()],
                'スコア': [normalized_scores[k] for k in normalized_scores.keys()],
                'レベル': [score_levels[k] for k in normalized_scores.keys()]
            })
            csv = df.to_csv(index=False, encoding='utf-8-sig')
            st.download_button(
                label="📥 CSVをダウンロード",
                data=csv,
                file_name="cognitive_test_results.csv",
                mime="text/csv"
            )

    st.markdown("---")

    # 履歴に保存
    if not st.session_state.history_saved:
        st.subheader("💾 この結果を履歴に保存")
        memo = st.text_input(
            "メモ（任意）",
            placeholder="例: 転職前、研修後、2024年春など",
            value=st.session_state.test_memo,
            key="memo_input"
        )
        st.session_state.test_memo = memo

        col1, col2 = st.columns([1, 3])
        with col1:
            if st.button("📝 履歴に保存", type="primary"):
                if add_test_result(st.session_state.answers, results, memo):
                    st.session_state.history_saved = True
                    st.success("✅ 履歴に保存しました！")
                    st.rerun()
                else:
                    st.error("保存に失敗しました。")

        with col2:
            if st.button("保存せずにスキップ"):
                st.session_state.history_saved = True
                st.rerun()
    else:
        st.success("✅ この結果は履歴に保存されています")

    st.markdown("---")

    # テストをやり直すボタン
    if st.button("🔄 テストをやり直す"):
        st.session_state.answers = {}
        st.session_state.current_question = 1
        st.session_state.test_completed = False
        st.session_state.history_saved = False
        st.session_state.test_memo = ""
        st.session_state.page = "test"
        st.rerun()

def render_history_page():
    """履歴ページを表示"""
    st.header("📚 テスト履歴")
    st.markdown("---")

    history_summary = get_history_summary()

    if not history_summary:
        st.info("まだテスト履歴がありません。新しいテストを実施してください。")
        if st.button("🚀 新しいテストを始める"):
            st.session_state.page = "test"
            st.session_state.answers = {}
            st.session_state.current_question = 1
            st.session_state.test_completed = False
            st.session_state.history_saved = False
            st.rerun()
        return

    st.write(f"**保存されているテスト結果: {len(history_summary)}件**")
    st.markdown("---")

    # 履歴一覧を表示
    for entry in history_summary:
        dt = entry["datetime"]
        date_str = dt.strftime("%Y年%m月%d日 %H:%M")

        with st.expander(f"📅 {date_str} - {entry['top_type']} ({entry['top_score']:.1f}点)"):
            col1, col2 = st.columns([3, 1])

            with col1:
                st.write(f"**トップタイプ:** {entry['top_type']}")
                st.write(f"**スコア:** {entry['top_score']:.1f}点")
                st.write(f"**複合タイプ:** {entry['composite_type']}")
                if entry['memo']:
                    st.write(f"**メモ:** {entry['memo']}")

            with col2:
                if st.button("詳細を見る", key=f"view_{entry['id']}"):
                    st.session_state.selected_history_id = entry['id']
                    st.session_state.page = "history_detail"
                    st.rerun()

                if st.button("🗑️ 削除", key=f"del_{entry['id']}"):
                    if delete_test_result(entry['id']):
                        st.success("削除しました")
                        st.rerun()
                    else:
                        st.error("削除に失敗しました")

    st.markdown("---")

    # スコア推移グラフ
    if len(history_summary) >= 2:
        st.subheader("📈 スコアの推移")
        trends = get_score_trends(limit=10)

        if trends["timestamps"]:
            fig = go.Figure()

            colors = {
                "visual": "rgb(99, 110, 250)",
                "spatial": "rgb(239, 85, 59)",
                "narrative": "rgb(0, 204, 150)",
                "logical": "rgb(171, 99, 250)",
                "auditory": "rgb(255, 161, 90)",
                "rhythm": "rgb(25, 211, 243)"
            }

            for type_key, type_name in COGNITIVE_TYPES.items():
                fig.add_trace(go.Scatter(
                    x=trends["dates"],
                    y=trends[type_key],
                    mode='lines+markers',
                    name=type_name,
                    line=dict(color=colors.get(type_key, "gray"), width=2),
                    marker=dict(size=8)
                ))

            fig.update_layout(
                title="認知タイプスコアの推移",
                xaxis_title="テスト日時",
                yaxis_title="スコア",
                yaxis=dict(range=[0, 100]),
                height=400,
                hovermode='x unified'
            )

            st.plotly_chart(fig, use_container_width=True)

def render_history_detail_page():
    """履歴詳細ページを表示"""
    if not st.session_state.selected_history_id:
        st.warning("履歴が選択されていません")
        if st.button("履歴一覧に戻る"):
            st.session_state.page = "history"
            st.rerun()
        return

    entry = get_test_result(st.session_state.selected_history_id)
    if not entry:
        st.error("履歴が見つかりませんでした")
        if st.button("履歴一覧に戻る"):
            st.session_state.page = "history"
            st.rerun()
        return

    # 日時とメモを表示
    dt = datetime.fromisoformat(entry["timestamp"])
    st.header(f"📊 テスト結果 - {dt.strftime('%Y年%m月%d日 %H:%M')}")

    if entry.get("memo"):
        st.info(f"**メモ:** {entry['memo']}")

    st.markdown("---")

    # 結果を再構成
    results = entry["results"]
    normalized_scores = results["normalized_scores"]
    top_types_data = results["top_types"]
    composite_type = results.get("composite_type")
    score_levels = results["score_levels"]

    # top_typesを再構成
    top_types = [(t["key"], t["name"], t["score"]) for t in top_types_data]

    # 上位3タイプを表示
    st.subheader("🏆 上位3タイプ")
    cols = st.columns(3)
    medals = ["🥇", "🥈", "🥉"]

    for i, (col, (type_key, type_name, score)) in enumerate(zip(cols, top_types)):
        with col:
            st.metric(
                label=f"{medals[i]} {type_name}",
                value=f"{score:.1f}点"
            )

    st.markdown("---")

    # 複合タイプの表示
    if composite_type:
        st.subheader("✨ 複合タイプ")
        st.success(f"### {composite_type}")

    st.markdown("---")

    # グラフ表示
    col1, col2 = st.columns(2)

    with col1:
        radar_fig = create_radar_chart(normalized_scores)
        st.plotly_chart(radar_fig, use_container_width=True)

    with col2:
        bar_fig = create_bar_chart(normalized_scores, top_types)
        st.plotly_chart(bar_fig, use_container_width=True)

    st.markdown("---")

    # 戻るボタン
    if st.button("← 履歴一覧に戻る"):
        st.session_state.page = "history"
        st.session_state.selected_history_id = None
        st.rerun()

def render_compare_page():
    """比較ページを表示"""
    st.header("🔄 テスト結果の比較")
    st.markdown("---")

    history_summary = get_history_summary()

    if len(history_summary) < 2:
        st.info("比較するには、少なくとも2つのテスト結果が必要です。")
        if st.button("🚀 新しいテストを始める"):
            st.session_state.page = "test"
            st.session_state.answers = {}
            st.session_state.current_question = 1
            st.session_state.test_completed = False
            st.session_state.history_saved = False
            st.rerun()
        return

    st.write("比較したいテスト結果を選択してください（最大5つ）")

    # 選択可能なテストのリストを作成
    options = []
    for entry in history_summary:
        dt = entry["datetime"]
        date_str = dt.strftime("%Y年%m月%d日 %H:%M")
        memo = f" - {entry['memo']}" if entry['memo'] else ""
        label = f"{date_str}{memo} ({entry['top_type']})"
        options.append((entry['id'], label))

    selected_ids = st.multiselect(
        "テストを選択",
        options=[opt[0] for opt in options],
        format_func=lambda x: next(opt[1] for opt in options if opt[0] == x),
        max_selections=5
    )

    if len(selected_ids) >= 2:
        comparison_data = get_comparison_data(selected_ids)

        # 比較グラフを作成
        st.subheader("📊 スコア比較")

        # レーダーチャート
        fig_radar = go.Figure()

        colors = ['rgb(99, 110, 250)', 'rgb(239, 85, 59)', 'rgb(0, 204, 150)',
                  'rgb(171, 99, 250)', 'rgb(255, 161, 90)']

        for i, test_info in enumerate(comparison_data['tests']):
            test_label = f"{test_info['date']}"
            if test_info['memo']:
                test_label += f" ({test_info['memo']})"

            values = []
            for type_key in COGNITIVE_TYPES.keys():
                values.append(comparison_data['scores'][type_key][i])

            fig_radar.add_trace(go.Scatterpolar(
                r=values,
                theta=list(COGNITIVE_TYPES.values()),
                fill='toself',
                name=test_label,
                line=dict(color=colors[i % len(colors)], width=2)
            ))

        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=True,
            height=500,
            title="複数回テストのレーダーチャート比較"
        )

        st.plotly_chart(fig_radar, use_container_width=True)

        # 棒グラフ（タイプ別）
        st.subheader("📈 タイプ別スコア推移")

        df_data = []
        for type_key, type_name in COGNITIVE_TYPES.items():
            for i, test_info in enumerate(comparison_data['tests']):
                test_label = test_info['date']
                if test_info['memo']:
                    test_label = test_info['memo']

                df_data.append({
                    'タイプ': type_name,
                    'テスト': test_label,
                    'スコア': comparison_data['scores'][type_key][i]
                })

        df = pd.DataFrame(df_data)

        fig_bar = px.bar(
            df,
            x='タイプ',
            y='スコア',
            color='テスト',
            barmode='group',
            height=400,
            title="タイプ別スコア比較"
        )

        fig_bar.update_layout(yaxis=dict(range=[0, 100]))

        st.plotly_chart(fig_bar, use_container_width=True)

    elif len(selected_ids) == 1:
        st.warning("比較するには、少なくとも2つのテスト結果を選択してください。")

def main():
    """メインアプリケーション"""
    render_header()

    # サイドバー
    with st.sidebar:
        st.title("📋 メニュー")
        st.markdown("---")

        if st.button("🚀 新しいテスト", use_container_width=True):
            st.session_state.page = "test"
            st.session_state.answers = {}
            st.session_state.current_question = 1
            st.session_state.test_completed = False
            st.session_state.history_saved = False
            st.session_state.test_memo = ""
            st.rerun()

        if st.button("📚 履歴を見る", use_container_width=True):
            st.session_state.page = "history"
            st.rerun()

        if st.button("🔄 結果を比較", use_container_width=True):
            st.session_state.page = "compare"
            st.rerun()

        st.markdown("---")

        # 履歴件数を表示
        history_summary = get_history_summary()
        st.metric("保存されている履歴", f"{len(history_summary)}件")

    # ページ表示
    if st.session_state.page == "test":
        if not st.session_state.test_completed:
            # イントロダクション
            if st.session_state.current_question == 1 and len(st.session_state.answers) == 0:
                st.markdown("""
                ## ようこそ！

                このテストは、あなたの**認知特性**を測定し、6つのタイプを数値化するテストです。

                ### 測定する6つの認知タイプ

                1. **ビジュアル記憶型** - 視覚情報を写真のように記憶・処理
                2. **空間構造型** - 3D的・立体的に物事を理解・記憶
                3. **物語構築型** - ストーリーや文脈として情報を処理
                4. **論理分析型** - 体系的・論理的に情報を整理
                5. **聴覚言語型** - 音声や会話として情報を記憶・処理
                6. **リズム音響型** - 音・リズム・メロディとして情報を記憶

                ### テストについて

                - **質問数:** 66問
                - **所要時間:** 約10〜15分
                - **回答方法:** 各質問に5段階で回答
                - 正直に、直感的に答えることをお勧めします

                準備ができたら、下の「テストを始める」ボタンをクリックしてください。
                """)

                st.markdown("---")

                if st.button("テストを始める 🚀", type="primary"):
                    st.session_state.current_question = 1
                    st.rerun()
            else:
                # 質問ページを表示
                render_question_page()
        else:
            # 結果ページを表示
            render_results_page()

    elif st.session_state.page == "history":
        render_history_page()

    elif st.session_state.page == "history_detail":
        render_history_detail_page()

    elif st.session_state.page == "compare":
        render_compare_page()

if __name__ == "__main__":
    main()
