import streamlit as st, random
st.set_page_config(page_title="生詞測驗生成器")
st.title("生詞測驗生成器")
st.write("每行輸入一組「生詞,釋義」。系統以其他詞義作為干擾選項。")
raw=st.text_area("生詞與釋義", "方便,便利、適合\n安排,事先計畫並處理\n經驗,由實際經歷得到的知識或技能\n環境,周圍的情況")
count=st.slider("每題選項數",3,4,4)
if st.button("建立測驗"):
    pairs=[]
    for line in raw.splitlines():
        if "," in line:
            w,m=line.split(",",1); pairs.append((w.strip(),m.strip()))
    if len(pairs)<3: st.error("至少輸入3組詞彙與釋義。")
    else: st.session_state["pairs"]=pairs
if "pairs" in st.session_state:
    pairs=st.session_state["pairs"]
    st.subheader("學生測驗")
    for i,(word,meaning) in enumerate(pairs):
        wrong=[m for w,m in pairs if w!=word]
        opts=[meaning]+random.sample(wrong,min(count-1,len(wrong)))
        random.Random(i).shuffle(opts)
        st.radio(f"{i+1}.「{word}」的意思是？",opts,key=f"ans{i}")
    if st.button("批改答案"): 
        score=0
        for i,(w,m) in enumerate(pairs):
            if st.session_state.get(f"ans{i}")==m: score+=1
        st.success(f"得分：{score}/{len(pairs)}")
        with st.expander("查看答案"): 
            for w,m in pairs: st.write(f"{w}：{m}")
