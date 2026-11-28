# -*- coding: utf-8 -*-
"""模拟家庭硬件接口：设备状态 + 传感器读数"""


class HomeHardwareAPI:
    """用实例属性模拟家里的电器和传感器，无需真实硬件"""

    def __init__(self) -> None:
        self.light_status = "off"
        self.curtain_status = "closed"
        self.humidifier_status = "off"
        self.tv_status = "off"
        self.fridge_temperature = 4.0   # 摄氏度
        self.air_conditioner_status = "off"
        self.temperature = 22.5         # 当前室内温度
        self.humidity = 50.0            # 当前湿度

    # ---------- 执行类 ----------
    def toggle_light(self, action: str) -> str:
        if action.lower() == "on":
            self.light_status = "on"
            return "灯已打开。"
        if action.lower() == "off":
            self.light_status = "off"
            return "灯已关闭。"
        return "无效操作，请输入 on 或 off。"

    def control_curtains(self, action: str) -> str:
        if action.lower() == "open":
            self.curtain_status = "open"
            return "窗帘已打开。"
        if action.lower() == "close":
            self.curtain_status = "closed"
            return "窗帘已关闭。"
        return "无效操作，请输入 open 或 close。"

    def control_humidifier(self, action: str) -> str:
        if action.lower() == "on":
            self.humidifier_status = "on"
            return "加湿器已打开。"
        if action.lower() == "off":
            self.humidifier_status = "off"
            return "加湿器已关闭。"
        return "无效操作，请输入 on 或 off。"

    def control_tv(self, action: str) -> str:
        if action.lower() == "on":
            self.tv_status = "on"
            return "电视已打开。"
        if action.lower() == "off":
            self.tv_status = "off"
            return "电视已关闭。"
        return "无效操作，请输入 on 或 off。"

    def adjust_fridge_temperature(self, temperature: float) -> str:
        self.fridge_temperature = temperature
        return f"冰箱温度已设置为 {temperature}°C。"

    def control_air_conditioner(self, action: str) -> str:
        if action.lower() == "on":
            self.air_conditioner_status = "on"
            return "空调已打开。"
        if action.lower() == "off":
            self.air_conditioner_status = "off"
            return "空调已关闭。"
        return "无效操作，请输入 on 或 off。"

    # ---------- 感知类 ----------
    def get_temperature(self) -> str:
        return f"当前室内温度是 {self.temperature}°C。"

    def get_humidity(self) -> str:
        return f"当前室内湿度是 {self.humidity}%。"

    def get_status(self) -> str:
        """返回所有设备的当前状态，供 Agent 和用户查看"""
        return (
            f"灯：{self.light_status}；窗帘：{self.curtain_status}；"
            f"加湿器：{self.humidifier_status}；电视：{self.tv_status}；"
            f"空调：{self.air_conditioner_status}；"
            f"冰箱温度：{self.fridge_temperature}°C；"
            f"室内温度：{self.temperature}°C；湿度：{self.humidity}%"
        )
