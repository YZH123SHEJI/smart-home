# -*- coding: utf-8 -*-
"""思考模块：根据环境/设备状态给建议 + 用户习惯记录分析"""
import datetime

from .tools import home


def provide_suggestions() -> list:
    """根据当前温湿度和电器状态生成建议（修复原文的字符串比较 bug）"""
    suggestions = []

    if home.temperature > 28:
        suggestions.append("室内温度偏高，要不要我帮你把空调打开？")
    elif home.temperature < 18:
        suggestions.append("室内有点冷，需要我开空调取暖吗？")

    if home.humidity < 30:
        suggestions.append("空气有点干燥，要不要打开加湿器？")
    elif home.humidity > 70:
        suggestions.append("湿度偏高，建议开窗通风。")

    # 原文用 get_temperature().split()[2] > "25" 是字符串比较，这里改成数值比较
    if home.light_status == "on" and home.temperature > 25:
        suggestions.append("灯还开着而且室内偏热，关灯可以稍微省点电。")

    if home.tv_status == "on":
        suggestions.append("电视正在播放，需要我帮你关掉吗？")

    return suggestions


class UserHabits:
    """记录用户操作并按时间段统计习惯"""

    def __init__(self) -> None:
        self.history: list = []

    def log_action(self, action: str, timestamp: datetime.datetime | None = None) -> None:
        if timestamp is None:
            timestamp = datetime.datetime.now()
        self.history.append((action, timestamp))

    def analyze_habits(self) -> dict:
        habits: dict = {}
        for action, timestamp in self.history:
            time_of_day = timestamp.strftime("%H:%M")
            habits.setdefault(time_of_day, []).append(action)
        return habits

    def summarize(self) -> str:
        """把习惯统计转成中文描述，供 Agent 参考"""
        habits = self.analyze_habits()
        if not habits:
            return "暂无习惯记录。"
        lines = []
        for time, actions in sorted(habits.items()):
            lines.append(f"- {time}：{', '.join(actions)}")
        return "\n".join(lines)
