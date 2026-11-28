# -*- coding: utf-8 -*-
"""把硬件接口封装成 LangChain 1.x 的 @tool 工具"""
from langchain_core.tools import tool

from .hardware import HomeHardwareAPI

home = HomeHardwareAPI()


@tool
def toggle_light(action: str) -> str:
    """打开或关闭客厅的灯。action 只能是 'on'（开）或 'off'（关）。"""
    return home.toggle_light(action)


@tool
def control_curtains(action: str) -> str:
    """打开或关闭窗帘。action 只能是 'open'（开）或 'close'（关）。"""
    return home.control_curtains(action)


@tool
def control_humidifier(action: str) -> str:
    """打开或关闭加湿器。action 只能是 'on'（开）或 'off'（关）。"""
    return home.control_humidifier(action)


@tool
def control_tv(action: str) -> str:
    """打开或关闭电视。action 只能是 'on'（开）或 'off'（关）。"""
    return home.control_tv(action)


@tool
def adjust_fridge_temperature(temperature: float) -> str:
    """设置冰箱的冷藏温度（摄氏度），例如 4 或 -2。"""
    return home.adjust_fridge_temperature(temperature)


@tool
def control_air_conditioner(action: str) -> str:
    """打开或关闭空调。action 只能是 'on'（开）或 'off'（关）。"""
    return home.control_air_conditioner(action)


@tool
def get_temperature() -> str:
    """读取当前室内温度（摄氏度）。用户问温度、热不热、冷不冷时调用。"""
    return home.get_temperature()


@tool
def get_humidity() -> str:
    """读取当前室内湿度（百分比）。用户问湿度、空气干不干时调用。"""
    return home.get_humidity()


@tool
def get_home_status() -> str:
    """获取所有家电的当前状态和传感器读数。用户问家里设备状态、哪些设备开着时调用。"""
    return home.get_status()


TOOLS = [
    toggle_light,
    control_curtains,
    control_humidifier,
    control_tv,
    adjust_fridge_temperature,
    control_air_conditioner,
    get_temperature,
    get_humidity,
    get_home_status,
]
