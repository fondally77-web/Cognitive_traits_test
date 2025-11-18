# -*- coding: utf-8 -*-
"""
認知特性テストの質問データ
"""

# 認知タイプの定義
COGNITIVE_TYPES = {
    "visual": "ビジュアル記憶型",
    "spatial": "空間構造型",
    "narrative": "物語構築型",
    "logical": "論理分析型",
    "auditory": "聴覚言語型",
    "rhythm": "リズム音響型"
}

# 基本質問（60問）- 各タイプ10問ずつ
BASIC_QUESTIONS = [
    # ビジュアル記憶型（1-10）
    {"id": 1, "text": "パーティーで一度会った人を、数週間後に偶然会っても顔を覚えていることが多い", "type": "visual"},
    {"id": 2, "text": "初めての場所へ行くとき、文字の説明を読むより地図を見る方が道順を理解しやすい", "type": "visual"},
    {"id": 3, "text": "読んだ本の内容を思い出すとき、文章よりもページのレイアウトや挿絵を思い出す", "type": "visual"},
    {"id": 4, "text": "プレゼン資料を作るとき、まず視覚的なデザインやレイアウトから考え始める", "type": "visual"},
    {"id": 5, "text": "お店の看板やロゴを一度見れば、次回も遠くから見つけられる", "type": "visual"},
    {"id": 6, "text": "色の組み合わせがおかしいデザインを見ると、すぐに違和感を感じる", "type": "visual"},
    {"id": 7, "text": "会議やセミナーでは、配布資料の図表を見ながら話を聞く方が理解しやすい", "type": "visual"},
    {"id": 8, "text": "数年前に訪れた場所の景色を、写真のように鮮明に思い出せることがよくある", "type": "visual"},
    {"id": 9, "text": "人を思い出すとき、その人の服装や髪型などの外見的特徴を先に思い出す", "type": "visual"},
    {"id": 10, "text": "新しいアプリやソフトは、画面を見ながら試しに操作して使い方を覚える", "type": "visual"},

    # 空間構造型（11-20）
    {"id": 11, "text": "一度通った道なら、迷わず戻れることが多い", "type": "spatial"},
    {"id": 12, "text": "家具を購入するとき、部屋に置いたときのサイズ感を頭の中で正確にイメージできる", "type": "spatial"},
    {"id": 13, "text": "荷物をカバンやトランクに詰めるとき、どう配置すれば効率的か立体的に考える", "type": "spatial"},
    {"id": 14, "text": "目的地への道順を考えるとき、自分の現在地と目的地の方角をすぐに理解できる", "type": "spatial"},
    {"id": 15, "text": "部屋の模様替えをするとき、配置を何パターンも頭の中でシミュレーションする", "type": "spatial"},
    {"id": 16, "text": "パズルやブロック遊びなど、立体的なものを組み立てるのが得意だ", "type": "spatial"},
    {"id": 17, "text": "道順を説明するとき、「3つ目の角」より「郵便局の先」のように目印で伝える", "type": "spatial"},
    {"id": 18, "text": "組み立て式の家具や製品を、形を見ながら完成させられることが多い", "type": "spatial"},
    {"id": 19, "text": "スーツケースに荷物を詰めるとき、どう配置すれば効率的か立体的に考える", "type": "spatial"},
    {"id": 20, "text": "地図を見るとき、平面の図から実際の地形や位置関係を頭の中で立体的に想像できる", "type": "spatial"},

    # 物語構築型（21-30）
    {"id": 21, "text": "何かを覚えるとき、単語の羅列よりもストーリーとして記憶する方が得意だ", "type": "narrative"},
    {"id": 22, "text": "ニュースや出来事を理解するとき、背景や経緯を含めて「物語」として把握する", "type": "narrative"},
    {"id": 23, "text": "人に説明するとき、具体的な例やエピソードを交えて話すことが多い", "type": "narrative"},
    {"id": 24, "text": "映画や小説の細かいストーリー展開を、かなり正確に覚えている", "type": "narrative"},
    {"id": 25, "text": "歴史を学ぶとき、年号より人物の行動や出来事の因果関係に興味を持つ", "type": "narrative"},
    {"id": 26, "text": "過去の出来事を思い出すとき、その時の状況や前後関係も一緒に思い出す", "type": "narrative"},
    {"id": 27, "text": "会議の内容を思い出すとき、誰が何を言ったかを時系列で再生できる", "type": "narrative"},
    {"id": 28, "text": "初対面の人の名前より、その人とどんな会話をしたかの方を覚えている", "type": "narrative"},
    {"id": 29, "text": "資料を読むとき、データより事例やケーススタディの方が記憶に残る", "type": "narrative"},
    {"id": 30, "text": "問題解決するとき、「この状況は以前の〇〇と似ている」と過去の経験と結びつける", "type": "narrative"},

    # 論理分析型（31-40）
    {"id": 31, "text": "情報を整理するとき、ほぼ毎回カテゴリや項目に分類してからまとめる", "type": "logical"},
    {"id": 32, "text": "新しいシステムやルールに出会ったとき、まず全体の仕組みを理解したくなる", "type": "logical"},
    {"id": 33, "text": "ノートを取るとき、箇条書きや図式、マインドマップなどを使って構造化する", "type": "logical"},
    {"id": 34, "text": "データや統計を見ると、自然とパターンや規則性を探している", "type": "logical"},
    {"id": 35, "text": "問題が発生したとき、感情より論理的に原因と解決策を考える", "type": "logical"},
    {"id": 36, "text": "ToDoリストやスケジュールを、優先度や関連性で体系的に管理している", "type": "logical"},
    {"id": 37, "text": "マニュアルや説明書を読むことが好きだ", "type": "logical"},
    {"id": 38, "text": "議論するとき、論理的な一貫性や矛盾点を指摘することが多い", "type": "logical"},
    {"id": 39, "text": "情報をまとめるとき、時系列より機能やテーマ別に分類する方が自然だ", "type": "logical"},
    {"id": 40, "text": "プロジェクトを始めるとき、まず全体の構造や工程を設計してから着手する", "type": "logical"},

    # 聴覚言語型（41-50）
    {"id": 41, "text": "会議や講義の内容を、耳で聞いて覚えられることが多い", "type": "auditory"},
    {"id": 42, "text": "電話番号や数字を覚えるとき、声に出してリズムをつけて覚える", "type": "auditory"},
    {"id": 43, "text": "人の声のトーンや話し方の特徴をよく覚えている", "type": "auditory"},
    {"id": 44, "text": "本を読むより、誰かが読み上げる音声で聞く方が内容が頭に入る", "type": "auditory"},
    {"id": 45, "text": "複雑な内容を理解するとき、誰かに口頭で説明してもらう方が早い", "type": "auditory"},
    {"id": 46, "text": "歌の歌詞を自然と覚えていることが多い", "type": "auditory"},
    {"id": 47, "text": "自分の考えを整理するとき、声に出して話すと思考がまとまりやすい", "type": "auditory"},
    {"id": 48, "text": "会議で誰がどんなトーンで発言したかを、かなり詳しく覚えている", "type": "auditory"},
    {"id": 49, "text": "新しい言葉や用語を覚えるとき、声に出して繰り返すと記憶しやすい", "type": "auditory"},
    {"id": 50, "text": "誰かと話すとき、相手の表情より声のトーンから感情を読み取ることが多い", "type": "auditory"},

    # リズム音響型（51-60）
    {"id": 51, "text": "一度聞いた曲のメロディを、すぐに口ずさむことができる", "type": "rhythm"},
    {"id": 52, "text": "作業するときは、ほぼ毎回音楽をかけている", "type": "rhythm"},
    {"id": 53, "text": "周囲の環境音(鳥の声、車の音など)の変化によく気づく", "type": "rhythm"},
    {"id": 54, "text": "特定の音楽を聴くと、その曲を聴いていた頃の記憶が鮮明に蘇る", "type": "rhythm"},
    {"id": 55, "text": "情報を覚えるとき、リズムや語呂合わせにすると記憶しやすい", "type": "rhythm"},
    {"id": 56, "text": "楽器の音色の違いや、音の微妙なズレに敏感だ", "type": "rhythm"},
    {"id": 57, "text": "完全に静かな環境より、適度なBGMがある方が集中できる", "type": "rhythm"},
    {"id": 58, "text": "会議や授業で、話し手の声のリズムやテンポが気になることがある", "type": "rhythm"},
    {"id": 59, "text": "CMソングや店内BGMを、無意識のうちに覚えていることが多い", "type": "rhythm"},
    {"id": 60, "text": "タイピングやキーボードを打つ音のリズムが心地よいと感じる", "type": "rhythm"},
]

# 比較質問（6問）- 各タイプが2回ずつ登場
COMPARISON_QUESTIONS = [
    {
        "id": 61,
        "text": "料理のレシピを覚えるとき",
        "left": "写真付きのレシピを見る",
        "right": "作り方を口頭で聞く",
        "left_type": "visual",
        "right_type": "auditory"
    },
    {
        "id": 62,
        "text": "何かを説明するとき",
        "left": "図や配置図を描いて説明する",
        "right": "順番に話して説明する",
        "left_type": "spatial",
        "right_type": "narrative"
    },
    {
        "id": 63,
        "text": "集中して考え事をするとき",
        "left": "完全に静かな環境",
        "right": "音楽やBGMがある環境",
        "left_type": "logical",
        "right_type": "rhythm"
    },
    {
        "id": 64,
        "text": "場所を思い出すとき",
        "left": "写真のような景色の記憶",
        "right": "自分がどう移動したかの感覚",
        "left_type": "visual",
        "right_type": "spatial"
    },
    {
        "id": 65,
        "text": "音楽を聴くとき",
        "left": "歌詞の内容",
        "right": "メロディやリズム",
        "left_type": "auditory",
        "right_type": "rhythm"
    },
    {
        "id": 66,
        "text": "報告書を作るとき",
        "left": "時系列で経緯を説明する",
        "right": "項目別に分類する",
        "left_type": "narrative",
        "right_type": "logical"
    }
]

# 全質問を統合
def get_all_questions():
    """全66問の質問を返す"""
    return BASIC_QUESTIONS + COMPARISON_QUESTIONS

def get_question_by_id(question_id):
    """IDで質問を取得"""
    all_questions = get_all_questions()
    for q in all_questions:
        if q["id"] == question_id:
            return q
    return None

def is_comparison_question(question_id):
    """比較質問かどうかを判定"""
    return question_id >= 61
