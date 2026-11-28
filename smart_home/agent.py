# -*- coding: utf-8 -*-
"""家庭助手 Agent：LangChain 1.x create_agent + ChatTongyi + 工具 + 记忆"""
import os

from langchain.agents import create_agent
from langchain_community.chat_models.tongyi import ChatTongyi
from langgraph.checkpoint.memory import InMemorySaver

from .thinking import UserHabits, provide_suggestions
from .tools import TOOLS

SYSTEM_PROMPT = """你是"小管家"，一个智能家庭助手。你可以用工具控制家里的电器、读取温湿度传感器。

规则：
1. 用户要求开关灯、窗帘、加湿器、电视、空调，或调整冰箱温度时，必须调用对应工具，不要只说不做。
2. 用户问温度/湿度/设备状态时，先调用工具读取真实数据再回答。
3. 用户说"开灯""关电视"这类简短指令时，action 参数用 on/off；窗帘用 open/close。
4. 一次可以说多个需求，你要逐个调用工具完成。
5. 用中文回答，语气自然亲切，简短即可。
6. 回答后附上工具执行的结果说明，让用户知道操作已完成。"""

HOME_HABITS = UserHabits()


class HomeAgent:
    def __init__(self, api_key: str, thread_id: str = "home-001") -> None:
        llm = ChatTongyi(model="qwen-plus", dashscope_api_key=api_key)
        self.checkpointer = InMemorySaver()
        self.agent = create_agent(
            model=llm,
            tools=TOOLS,
            system_prompt=SYSTEM_PROMPT,
            checkpointer=self.checkpointer,
        )
        self.config = {"configurable": {"thread_id": thread_id}}

    def chat(self, user_input: str) -> tuple:
        """执行一轮对话，返回 (回答, 是否调用了工具)"""
        result = self.agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},
            config=self.config,
        )
        answer = result["messages"][-1].content
        called = any(getattr(m, "tool_calls", None) for m in result["messages"])
        return answer, called

    @staticmethod
    def suggestions() -> list:
        return provide_suggestions()
