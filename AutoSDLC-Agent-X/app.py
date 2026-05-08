import streamlit as st
from core.workflow import create_sdlc_graph

st.set_page_config(page_title="MiMo SDLC Auto-Agent", layout="wide")
st.title("🚀 MiMo-SDLC: 多智能体全自动开发站")

task_input = st.text_area("输入开发需求 (例如: 写一个带 JWT 认证的 FastAPI 后端):")

if st.button("开始自动化流程"):
    graph = create_sdlc_graph()
    initial_state = {
        "task": task_input,
        "revision_number": 0,
        "history": []
    }

    with st.status("Agent 正在协同工作中...", expanded=True) as status:
        for output in graph.stream(initial_state):
            for key, value in output.items():
                st.write(f"### 🤖 Node: {key}")
                if "plan" in value: st.info(f"方案设计已完成")
                if "code" in value: st.code(value["code"], language='python')
                if "review_feedback" in value: st.warning(f"审计意见: {value['review_feedback']}")
        status.update(label="开发任务已闭环！", state="complete")