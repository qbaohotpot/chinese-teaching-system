import streamlit as st, random
st.set_page_config(page_title="華語句子排序練習器")
st.title("華語句子排序練習器")
st.write("教師輸入正確句子，系統打亂詞語，學生重新排列。")
sentences=st.text_area("每行輸入一句完整句子", "我每天早上七點起床。\n因為下雨，所以我帶雨傘。\n他正在圖書館看書。")
if st.button("產生排序練習"):
    rows=[]
    for line in sentences.splitlines():
        words=line.strip().replace("。","").split()
        if len(words)<2:
            # For Chinese sentences without spaces, split into short character groups.
            s=line.strip().replace("。","")
            words=[s[i:i+2] for i in range(0,len(s),2)]
        if len(words)>1: rows.append((line.strip(),words))
    st.session_state["rows"]=rows
if "rows" in st.session_state:
    for i,(answer,words) in enumerate(st.session_state["rows"]):
        mixed=words[:]; random.Random(i+17).shuffle(mixed)
        st.markdown(f"**第{i+1}題**")
        st.write(" / ".join(mixed))
        st.text_input("請輸入正確句子",key=f"student{i}")
    if st.button("檢查答案"):
        for i,(answer,words) in enumerate(st.session_state["rows"]):
            user=st.session_state.get(f"student{i}","").strip().replace(" ","")
            correct=answer.replace(" ","")
            st.write(f"第{i+1}題："+("正確" if user.rstrip("。")==correct.rstrip("。") else f"參考答案：{answer}"))
