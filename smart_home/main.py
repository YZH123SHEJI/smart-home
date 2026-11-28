# -*- coding: utf-8 -*-
"""家庭助手 Agent - 终端交互入口"""
import os
import warnings

from langchain_core._api.deprecation import LangChainDeprecationWarning

from .agent import HOME_HABITS, HomeAgent
from .tools import home

warnings.filterwarnings("ignore", category=LangChainDeprecationWarning)


def main() -> None:
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        raise SystemExit(
            "未找到环境变量 DASHSCOPE_API_KEY。\n"
            "请在 PowerShell 执行：setx DASHSCOPE_API_KEY \"你的真实Key\"\n"
            "然后重新打开终端再运行。"
        )

    assistant = HomeAgent(api_key)

    print("\n" + "=" * 52)
    print("  小管家 - LangChain 家庭助手 Agent")
    print("  试着说：开灯 / 打开窗帘 / 现在室温多少 / 家里设备状态")
    print("  输入 exit 或 quit 退出")
    print("=" * 52 + "\n")

    while True:
        try:
            user_input = input("主人: ")
        except (KeyboardInterrupt, EOFError):
            print("\n再见！")
            break

        if user_input.strip().lower() in ("exit", "quit"):
            # 退出前记录习惯并给建议
            HOME_HABITS.log_action("结束对话")
            suggestions = assistant.suggestions()
            print("小管家: 好的，我先记录一下。")
            if suggestions:
                print("\n--- 小管家建议 ---")
                for s in suggestions:
                    print(f"  · {s}")
                print("（输入 yes 可以让我执行建议）")
                if input("是否执行建议？[y/N]: ").strip().lower() in ("y", "yes"):
                    for s in suggestions:
                        print(f"  → 已记录：{s}")
            print("再见！")
            break

        if not user_input.strip():
            continue

        HOME_HABITS.log_action(user_input)
        try:
            answer, _ = assistant.chat(user_input)
            print(f"小管家: {answer}")
        except Exception as e:
            print(f"[出错] {type(e).__name__}: {e}")

    print(f"\n本次操作习惯记录：{HOME_HABITS.summarize()}")
    print(f"设备最终状态：{home.get_status()}")


if __name__ == "__main__":
    main()
