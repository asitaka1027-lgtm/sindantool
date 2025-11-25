import streamlit as st

# -------------------------
# 共通ヘルパー
# -------------------------
def score_to_grade(score: int):
    """
    1〜5点の満足度を A/B/C に変換
    """
    if score >= 4:
        return "A", "良好"
    elif score >= 2:
        return "B", "要改善"
    else:
        return "C", "危険"


def decide_plan(min_score: int, motivation: int):
    """
    最低スコア＆本気度から
    何もしない / Aプラン / Bプラン をざっくり決定
    """
    # すべてA & やる気低めなら「何もしない」
    if min_score >= 4 and motivation <= 6:
        return "何もしない"
    # Cがある & 本気度高めならBプラン推奨
    if min_score <= 1 and motivation >= 6:
        return "Bプラン"
    # それ以外はAプラン
    return "Aプラン"


# -------------------------
# 飲食店向けツール
# -------------------------
def render_restaurant_tool():
    st.header("飲食店向け 無料診断ツール")

    st.markdown("まずは、オーナーさんへのヒアリング内容を入力してください。")

    with st.form("restaurant_form"):
        st.subheader("① 基本情報")
        shop_name = st.text_input("店舗名（任意）")
        gyotai = st.text_input("業態（例：居酒屋、イタリアン、ラーメンなど）")
        seats = st.text_input("席数（例：24席）")
        unit_price = st.text_input("平均客単価（例：3,500円）")
        reserve_ratio = st.selectbox(
            "予約比率（予約：飛び込みの感覚）",
            ["ほぼ予約", "予約が多め", "半々くらい", "飛び込みが多め", "ほぼ飛び込み"],
        )

        st.subheader("② 予約の入り口")
        entry_channels = st.text_area(
            "予約の入り口と件数感（例：電話◯割、インスタDM◯割、ホットペッパー◯割など）",
            height=100,
        )

        st.subheader("③ 予約・売上・スタッフ管理")
        management_method = st.text_area(
            "予約・売上・スタッフ管理の方法（紙・エクセル・システムなど、ダブルブッキングの不安なども）",
            height=100,
        )

        st.subheader("④ 集客導線（Googleマップ・HP・SNS）")
        marketing_flow = st.text_area(
            "Googleマップ・HP・SNSの状況（更新頻度・誰が管理しているか・集客への手応えなど）",
            height=120,
        )

        st.subheader("⑤ 写真・見せ方")
        photo_status = st.text_area(
            "現在使っている写真の状態（プロ撮影／自分で撮影／昔のまま 等）と満足度",
            height=100,
        )

        st.subheader("⑥ 今後の方針・温度感")
        future_policy = st.text_area(
            "今後の方針（新規客を増やしたい／常連を増やしたい 等）、売上目標などがあれば記入",
            height=100,
        )
        motivation = st.slider(
            "予約まわり・集客を、本気でテコ入れしたい度合い（10点満点）",
            min_value=0,
            max_value=10,
            value=7,
        )

        st.markdown("---")
        st.subheader("自己評価（ざっくりでOK）")
        st.caption("オーナーさんの感覚ベースで大丈夫です。")

        score_reserve_flow = st.slider(
            "予約導線（電話・ネット・SNSなど）の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=3,
        )
        score_management = st.slider(
            "予約・売上・スタッフ管理の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=3,
        )
        score_marketing = st.slider(
            "集客導線（Googleマップ・HP・SNS）の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=2,
        )
        score_photos = st.slider(
            "写真・見せ方の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=2,
        )

        st.markdown("---")
        other_concerns = st.text_area(
            "他に気になっていること・不安なこと（任意）",
            height=80,
        )

        submitted = st.form_submit_button("診断する")

    if not submitted:
        return

    # 評価変換
    grade_reserve_flow, label_reserve_flow = score_to_grade(score_reserve_flow)
    grade_management, label_management = score_to_grade(score_management)
    grade_marketing, label_marketing = score_to_grade(score_marketing)
    grade_photos, label_photos = score_to_grade(score_photos)

    min_score = min(
        score_reserve_flow, score_management, score_marketing, score_photos
    )
    recommended_plan = decide_plan(min_score, motivation)

    # 優先課題ざっくり決定（点数が低いものから）
    issues = []
    if score_marketing <= 2:
        issues.append("Googleマップ・HP・SNSなど、**集客導線の整備**")
    if score_reserve_flow <= 2:
        issues.append("電話・ネット・SNSを含めた**予約導線の整理・一本化**")
    if score_management <= 2:
        issues.append("予約・売上・スタッフの**一元管理体制づくり**")
    if score_photos <= 2:
        issues.append("**写真・見せ方の刷新（プロ撮影・見せ方の改善）**")

    # 3つまで
    issues = issues[:3]
    if not issues:
        issues = ["大きな致命傷はありませんが、全体的な微調整と仕組み化があるとさらに伸びそうです。"]

    # 表示
    st.markdown("## 【診断サマリ（飲食店向け）】")

    st.markdown("### ■ 店舗情報")
    st.write(f"業態：{gyotai or '（未入力）'}")
    st.write(f"席数・平均単価：{seats or '（未入力）'} / {unit_price or '（未入力）'}")
    st.write(f"予約比率（予約：飛び込みの感覚）：{reserve_ratio}")

    st.markdown("### ■ 診断結果（3段階評価）")

    st.write(
        f"**予約導線（電話・ネット・SNSなど）**  \n"
        f"→ 評価：{grade_reserve_flow}（{label_reserve_flow}）  \n"
        f"→ コメント：オーナーの自己評価から見ると、現在の予約導線は『{label_reserve_flow}』レベルです。"
        f" {entry_channels or '（詳細な補足は入力なし）'}"
    )

    st.write(
        f"**予約・売上・スタッフ管理**  \n"
        f"→ 評価：{grade_management}（{label_management}）  \n"
        f"→ コメント：管理の仕組みは『{label_management}』レベルと推測されます。"
        f" {management_method or '（詳細な補足は入力なし）'}"
    )

    st.write(
        f"**集客導線（Googleマップ・HP・SNS）**  \n"
        f"→ 評価：{grade_marketing}（{label_marketing}）  \n"
        f"→ コメント：新規集客まわりの導線は『{label_marketing}』レベルです。"
        f" {marketing_flow or '（詳細な補足は入力なし）'}"
    )

    st.write(
        f"**写真・見せ方**  \n"
        f"→ 評価：{grade_photos}（{label_photos}）  \n"
        f"→ コメント：写真・ビジュアル面は『{label_photos}』と見えます。"
        f" {photo_status or '（詳細な補足は入力なし）'}"
    )

    st.markdown("### ■ 優先して手を付けるべき課題 TOP3")
    for i, issue in enumerate(issues, start=1):
        st.write(f"{i}. {issue}")

    st.markdown("### ■ おすすめの方針")

    st.write(f"この店舗にとって、現時点でもっとも現実的なのは **「{recommended_plan}」** です。")

    if recommended_plan == "何もしない":
        st.write(
            "- 現状、大きな致命傷は少なく、オーナーさんの本気度もそこまで高くないため、まずは自力でできる範囲の改善からで十分と考えられます。  \n"
            "- すぐに高額な投資をするより、Googleマップの基本情報整備や、写真の入れ替えなど、コストの低い改善から始めるのがおすすめです。"
        )
    elif recommended_plan == "Aプラン":
        st.write(
            "- 予約・売上・スタッフ管理をきちんと『見える化』し、ミスや機会損失を減らすことが優先度高めと考えられます。  \n"
            "- まずは **自社予約システム＋Googleビジネスプロフィールの初期設定＋顧客情報の基礎作り** を入れるAプランが現実的です。  \n"
            "- これにより、紙・エクセル管理から脱却し、どの導線から予約が入っているかも把握しやすくなります。"
        )
    else:  # Bプラン
        st.write(
            "- 予約の仕組みだけでなく、**新規集客と写真・見せ方** まで一気にテコ入れした方が効果が出やすい状態です。  \n"
            "- **予約システム＋Googleマップ整備＋プロ撮影を一式で導入** することで、以下のようなメリットが期待できます：  \n"
            "  - 予約の取りこぼし・ダブルブッキングの不安を減らし、スタッフのシフトも組みやすくなる  \n"
            "  - Googleマップや予約ページの写真から『行きたくなる理由』が伝わり、新規のお客様が選びやすくなる  \n"
            "  - きれいな写真と口コミが積み重なることで、単価アップや“ちょっといいお店”ポジションも狙いやすくなる"
        )

    st.markdown("### ■ 次のアクション案")

    st.write("**すぐにやると良いこと（オーナー自身でできること）**")
    st.write(
        "- Googleマップの営業時間・メニュー・写真を一度見直し、今の実態とズレていないか確認する  \n"
        "- 現在の予約の入り口（電話・SNS・ポータルなど）を紙や図に書き出し、オーナー自身が全体像を把握する  \n"
        "- よく出るメニュー・人気メニューの写真を撮り直し、『初めての人に見せても恥ずかしくないか？』をチェックする"
    )

    st.write("**外部のWEB会社に任せた方がいいこと**")
    st.write(
        "- 自社予約システムの導入・Googleビジネスプロフィールの初期設定・顧客情報の設計  \n"
        "- プロカメラマンによる店舗・料理撮影と、その写真を活かした予約ページ・Googleマップの整備"
    )

    if other_concerns:
        st.markdown("### ■ その他メモ")
        st.write(other_concerns)


# -------------------------
# サロン向けツール
# -------------------------
def render_salon_tool():
    st.header("サロン向け 無料診断ツール")

    st.markdown("サロンオーナーさんへのヒアリング内容を入力してください。")

    with st.form("salon_form"):
        st.subheader("① 基本情報")
        salon_name = st.text_input("サロン名（任意）")
        salon_type = st.text_input("種別（美容室／ネイル／まつエク／エステ／整体など）")
        seats_beds = st.text_input("席数／ベッド数（例：セット面3席、ベッド2台など）")
        staff_count = st.text_input("スタッフ人数（例：3名）")
        unit_price = st.text_input("客単価の目安（例：8,000円）")
        daily_visits = st.text_input("1日の来店数の目安（例：8〜10名）")

        st.subheader("② 予約の入り口")
        entry_channels = st.text_area(
            "予約のメイン経路・件数感（電話／LINE／ホットペッパー／自社サイト予約など）",
            height=100,
        )

        st.subheader("③ 予約・売上・スタッフ・指名管理")
        management_method = st.text_area(
            "予約管理方法・指名／フリーの把握・スタッフ別売上の見え方など",
            height=120,
        )

        st.subheader("④ リピート導線（既存顧客）")
        repeat_flow = st.text_area(
            "次回予約の取得状況・休眠客へのアプローチ・カルテの管理方法など",
            height=120,
        )

        st.subheader("⑤ 集客導線（新規）")
        marketing_flow = st.text_area(
            "Googleマップ・ホットペッパー・SNS（Instagram等）の状況と依存度・更新頻度など",
            height=120,
        )

        st.subheader("⑥ 写真・見せ方")
        photo_status = st.text_area(
            "店舗・施術・スタッフ写真の状態（プロ／自前・いつ撮影したか・魅力が伝わっているか）",
            height=100,
        )

        st.subheader("⑦ 温度感・目標")
        goals = st.text_area(
            "1年以内の売上目標・客数目標など（あれば）",
            height=80,
        )
        motivation = st.slider(
            "予約・リピート・集客をテコ入れしたい度合い（10点満点）",
            min_value=0,
            max_value=10,
            value=8,
        )

        st.markdown("---")
        st.subheader("自己評価（ざっくりでOK）")
        score_reserve_flow = st.slider(
            "予約導線（電話・LINE・ホットペッパー・ネット等）の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=3,
        )
        score_management = st.slider(
            "予約・売上・スタッフ／指名管理の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=3,
        )
        score_repeat = st.slider(
            "リピート導線（既存顧客・休眠客フォロー）の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=2,
        )
        score_marketing = st.slider(
            "集客導線（Googleマップ・HP・SNS・ポータル）の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=2,
        )
        score_photos = st.slider(
            "写真・見せ方の満足度（1〜5）",
            min_value=1,
            max_value=5,
            value=2,
        )

        st.markdown("---")
        other_concerns = st.text_area(
            "他に気になっていること・不安なこと（任意）",
            height=80,
        )

        submitted = st.form_submit_button("診断する")

    if not submitted:
        return

    # 評価変換
    grade_reserve_flow, label_reserve_flow = score_to_grade(score_reserve_flow)
    grade_management, label_management = score_to_grade(score_management)
    grade_repeat, label_repeat = score_to_grade(score_repeat)
    grade_marketing, label_marketing = score_to_grade(score_marketing)
    grade_photos, label_photos = score_to_grade(score_photos)

    min_score = min(
        score_reserve_flow,
        score_management,
        score_repeat,
        score_marketing,
        score_photos,
    )
    recommended_plan = decide_plan(min_score, motivation)

    # 優先課題
    issues = []
    if score_repeat <= 2:
        issues.append("**次回予約・既存顧客フォローの仕組み化（リピート導線の強化）**")
    if score_marketing <= 2:
        issues.append("Googleマップ・ホットペッパー・SNSなどによる**新規集客導線の整備**")
    if score_management <= 2:
        issues.append("スタッフ別売上・指名数を含めた**予約・指名管理の見える化**")
    if score_photos <= 2:
        issues.append("**店舗・施術・スタッフ写真の刷新**と、魅せ方の整理")
    if score_reserve_flow <= 2:
        issues.append("電話・LINE・ネット予約を含めた**予約導線の整理・一本化**")

    issues = issues[:3]
    if not issues:
        issues = ["全体的に大きな穴はありませんが、リピートと単価アップを意識した細かい改善でさらに伸ばせそうです。"]

    # 表示
    st.markdown("## 【診断サマリ（サロン向け）】")

    st.markdown("### ■ サロン情報")
    st.write(f"種別：{salon_type or '（未入力）'}")
    st.write(
        f"席数／ベッド数・スタッフ人数：{seats_beds or '（未入力）'} / {staff_count or '（未入力）'}"
    )
    st.write(
        f"客単価・来店頻度の感覚：{unit_price or '（未入力）'} / {daily_visits or '（未入力）'}"
    )

    st.markdown("### ■ 診断結果（3段階評価）")

    st.write(
        f"**予約導線（電話・LINE・ホットペッパー・ネット等）**  \n"
        f"→ 評価：{grade_reserve_flow}（{label_reserve_flow}）  \n"
        f"→ コメント：予約の入り口や導線は『{label_reserve_flow}』レベルです。"
        f" {entry_channels or '（詳細な補足は入力なし）'}"
    )

    st.write(
        f"**予約・売上・スタッフ／指名管理**  \n"
        f"→ 評価：{grade_management}（{label_management}）  \n"
        f"→ コメント：予約台帳・指名管理・スタッフ別売上の見え方は『{label_management}』レベルと推測されます。"
        f" {management_method or '（詳細な補足は入力なし）'}"
    )

    st.write(
        f"**リピート導線（既存顧客・休眠客フォロー）**  \n"
        f"→ 評価：{grade_repeat}（{label_repeat}）  \n"
        f"→ コメント：次回予約・休眠客フォローなど、リピートまわりは『{label_repeat}』レベルです。"
        f" {repeat_flow or '（詳細な補足は入力なし）'}"
    )

    st.write(
        f"**集客導線（Googleマップ・HP・SNS・ポータル）**  \n"
        f"→ 評価：{grade_marketing}（{label_marketing}）  \n"
        f"→ コメント：新規集客の導線は『{label_marketing}』レベルです。"
        f" {marketing_flow or '（詳細な補足は入力なし）'}"
    )

    st.write(
        f"**写真・見せ方**  \n"
        f"→ 評価：{grade_photos}（{label_photos}）  \n"
        f"→ コメント：ビジュアル面は『{label_photos}』レベルと見えます。"
        f" {photo_status or '（詳細な補足は入力なし）'}"
    )

    st.markdown("### ■ 優先して手を付けるべき課題 TOP3")
    for i, issue in enumerate(issues, start=1):
        st.write(f"{i}. {issue}")

    st.markdown("### ■ おすすめの方針")

    st.write(f"このサロンにとって、現時点でもっとも現実的なのは **「{recommended_plan}」** です。")

    if recommended_plan == "何もしない":
        st.write(
            "- 大きな致命傷は少なく、今すぐ大きな投資をしなくても、既存のポータルやLINE運用の見直しだけでも十分伸びしろがあります。  \n"
            "- まずは、次回予約率やリピート率を『今どれくらいか』見える化してから、必要に応じて外部サービスを検討するのがおすすめです。"
        )
    elif recommended_plan == "Aプラン":
        st.write(
            "- 予約・売上・指名を一元管理できる仕組みを整えることで、スタッフごとの強み・課題がはっきりし、リピートの底上げもしやすくなります。  \n"
            "- **自社予約システム＋Googleビジネスプロフィールの初期設定＋顧客情報の基本セットアップ** を行うAプランが現実的です。  \n"
            "- まずは『見える化』と『土台づくり』を整えることで、ホットペッパー依存から徐々に脱却する準備ができます。"
        )
    else:  # Bプラン
        st.write(
            "- 予約・売上・指名管理だけでなく、**新規集客とビジュアルの印象** を同時に変えていくフェーズです。  \n"
            "- **予約システム＋Googleマップ整備＋撮影** を一式で入れることで：  \n"
            "  - リピート導線（次回予約・LINE配信）をシステム上で管理しやすくなる  \n"
            "  - Googleマップや予約ページに『今のサロンらしさ』が伝わる写真を載せられる  \n"
            "  - 新規のお客様には“行きたくなる理由”を、既存のお客様には“また行きたくなるきっかけ”を同時に作れる  \n"
            "- 特に、ホットペッパー以外の導線を育てたい場合は、Bプランレベルで一気に土台を作る方が近道です。"
        )

    st.markdown("### ■ 次のアクション案")

    st.write("**オーナー自身で今すぐできること 3つ**")
    st.write(
        "- 直近1〜3ヶ月の『次回予約率』と『新規／リピート比率』をざっくりで良いので計算してみる  \n"
        "- GoogleマップやInstagramのプロフィール文・写真を見直し、“今のサロンの雰囲気”とズレていないかチェックする  \n"
        "- 休眠客（3〜6ヶ月来ていない人）に対して、手書きハガキ or LINEメッセージで声かけをする仕組みを考える"
    )

    st.write("**外部に任せた方がいいこと 2つ**")
    st.write(
        "- 自社予約システム導入・顧客情報／カルテのデジタル管理の設計  \n"
        "- サロンの世界観が伝わる、店舗・施術・スタッフの撮影と、予約ページ・Googleマップへの反映"
    )

    if other_concerns:
        st.markdown("### ■ その他メモ")
        st.write(other_concerns)


# -------------------------
# メイン
# -------------------------
def main():
    st.set_page_config(page_title="予約DX 無料診断ツール", layout="wide")
    st.title("宮城・東北エリア向け 予約DX 無料診断ツール（簡易版）")

    st.sidebar.title("診断タイプ")
    mode = st.sidebar.radio(
        "診断したい業種を選んでください：",
        ("飲食店向け", "サロン向け"),
    )

    if mode == "飲食店向け":
        render_restaurant_tool()
    else:
        render_salon_tool()


if __name__ == "__main__":
    main()
