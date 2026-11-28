# smart-home[smart_home_README.md](https://github.com/user-attachments/files/35544252/smart_home_README.md)
# 小管家 - LangChain 家庭助手 Agent


## 运行

双击 `run_home.bat`，输入指令回车，输入 `exit` 退出。退出时会给出节能建议，输入 `y` 确认。

示例指令：
- `把灯打开`
- `现在室内温度多少？`
- `帮我把窗帘打开，然后把电视关掉`
- `刚才我让你开了什么？`（测试记忆）

## 项目结构

```
smart_home/
├── hardware.py   # HomeHardwareAPI：模拟灯/窗帘/加湿器/电视/冰箱/空调 + 温湿度传感器
├── tools.py      # 9 个 @tool 工具（含 get_home_status），注意必须写 docstring
├── thinking.py   # 思考模块：温湿度/电器状态建议 + UserHabits 习惯记录分析
├── agent.py      # create_agent + ChatTongyi(qwen-plus) + InMemorySaver 记忆
└── main.py       # 终端交互入口
```



## 已验证（真实 API）

- 单工具调用：`把灯打开` → 灯状态变为 on
- 传感器读取：`现在室温多少` → 返回 22.5°C
- 多工具组合：`开窗帘 + 关电视` → 两个工具依次调用，状态均改变
- 对话记忆：`刚才我让你开了什么` → 准确回顾历史，无误调用工具
