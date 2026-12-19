streamlit
pandas
with tab3:
    st.subheader("📅 365日の偉人と言霊占い")
    JST = timezone(timedelta(hours=+9), 'JST')
    now_jst = datetime.now(JST)
import pandas as pd
from datetime import datetime, timezone, timedelta
    col_m, col_d = st.columns(2)
    with col_m:
        sel_m = st.selectbox("誕生月", list(range(1, 13)), index=now_jst.month - 1)
    with col_d:
        sel_d = st.selectbox("誕生日", list(range(1, 32)), index=now_jst.day - 1)

    date_sum = sel_m + sel_d
    d_loop, d_rank, d_desc = get_fortune(date_sum)
    with st.container(border=True):
        st.markdown(f"### ✨ {sel_m}月{sel_d}日の数霊：**{date_sum}画** ➜ 【{d_rank}】")
        st.write(d_desc)

    try:
        df_quotes = pd.read_csv("meigen.csv")
        hit = df_quotes[(df_quotes["month"] == sel_m) & (df_quotes["day"] == sel_d)]
        if not hit.empty:
            row = hit.iloc[0]
            person_name = str(row["name"])
            st.success(f"🌟 {person_name}（{row['year']}年生）")
            st.markdown(f"> **「{row['quote']}」**")
            p_total, p_det = calc_text_strokes(person_name, font_mode, kyu_dict, shin_dict)
            p_loop, p_rank, p_desc = get_fortune(p_total)
            with st.container(border=True):
                st.markdown(f"### 偉人の総格：**{p_total}画** ➜ 【{p_rank}】")
                st.caption(f"画数内訳：{p_det}")
                st.write(p_desc)
        else:
            st.info(f"{sel_m}月{sel_d}日の偉人は準備中です。meigen.csvに行を足すと表示されます。")
    except Exception as ex:
        st.error(f"データ読込エラー：{ex}")
tab1, tab2, tab3 = st.tabs(["👶 名前付け・人名（五格鑑定）", "🏢 商品名・会社名（総格鑑定）", "📅 365日の偉人と言霊"])
