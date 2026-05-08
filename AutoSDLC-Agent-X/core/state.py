from typing import TypedDict, List, Annotated
import operator

class AgentState(TypedDict):
    # 任务描述
    task: str
    # 架构设计方案
    plan: str
    # 生成的代码
    code: str
    # 审查意见
    review_feedback: str
    # 循环计数（防止无限递归，体现工程控制）
    revision_number: int
    # 历史记录
    history: Annotated[List[str], operator.add]