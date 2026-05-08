from langgraph.graph import StateGraph, END
from .state import AgentState
from agents.architect import architect_node
from agents.coder import coder_node
from agents.reviewer import reviewer_node

def create_sdlc_graph():
    workflow = StateGraph(AgentState)

    # 添加节点
    workflow.add_node("architect", architect_node)
    workflow.add_node("coder", coder_node)
    workflow.add_node("reviewer", reviewer_node)

    # 设置起点
    workflow.set_entry_point("architect")

    # 设置连线
    workflow.add_edge("architect", "coder")
    workflow.add_edge("coder", "reviewer")

    # 动态条件路由：审计不通过则打回 Coder，通过则结束
    workflow.add_conditional_edges(
        "reviewer",
        lambda x: "rebuild" if "REJECT" in x["review_feedback"] and x["revision_number"] < 3 else "end",
        {
            "rebuild": "coder",
            "end": END
        }
    )

    return workflow.compile()