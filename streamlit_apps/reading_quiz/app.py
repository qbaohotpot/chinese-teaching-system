import streamlit as st
st.set_page_config(page_title="閱讀理解工作單", layout="centered")
st.title("閱讀理解工作單生成器")
st.caption("貼上文章、建立題目與答案，產生可列印工作單。")
title=st.text_input("文章標題", "我的一天")
level=st.selectbox("程度", ["A1","A2","B1","B2"])
passage=st.text_area("閱讀文章", height=220, placeholder="請貼上繁體中文短文")
st.subheader("題目設定")
questions=[]
for i in range(1,4):
    q=st.text_input(f"第{i}題", key=f"q{i}", placeholder="輸入問題")
    ans=st.text_input(f"第{i}題參考答案", key=f"a{i}")
    if q: questions.append((q,ans))
if st.button("產生工作單"):
    if not passage.strip(): st.error("請先輸入文章。")
    else:
        st.session_state["sheet"]=(title,level,passage,questions)
if "sheet" in st.session_state:
    t,l,p,qs=st.session_state["sheet"]
    st.markdown(f"## {t}\n**程度：{l}**\n\n{p}\n\n### 閱讀理解")
    for i,(q,a) in enumerate(qs,1): st.write(f"{i}. {q}"); st.write("答案：________________________")
    with st.expander("教師答案"):
        for i,(q,a) in enumerate(qs,1): st.write(f"{i}. {a or '教師尚未填寫'}")
    st.download_button("下載工作單 TXT", f"{t}\n程度：{l}\n\n{p}\n\n" + "\n".join(f"{i}. {q}\n答案：____________" for i,(q,a) in enumerate(qs,1)), file_name="reading_worksheet.txt")
