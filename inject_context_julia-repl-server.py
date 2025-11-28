import json
import sys

def main():
    # 依然保留调试信息，让您知道它触发了
    print(">>> [DEBUG] Julia REPL Server Hook 检查启动...", file=sys.stderr)

    try:
        # 1. 读取输入
        raw_input = sys.stdin.read()
        if not raw_input:
            sys.exit(0)

        data = json.loads(raw_input)
        prompt = data.get("prompt", "").lower()

        # 2. 判定逻辑 - Julia REPL 相关关键词检测
        jl_keywords = ["jl", "julia"]
        repl_keywords = ["repl"]
        server_keywords = ["server"]

        jl_found = any(keyword in prompt for keyword in jl_keywords)
        repl_found = any(keyword in prompt for keyword in repl_keywords)
        server_found = any(keyword in prompt for keyword in server_keywords)

        # 触发条件：
        # 1) 包含 repl 则触发
        # 2) 包含 (jl or julia) and repl 则触发
        # 3) 包含 (jl or julia) and server则触发
        condition_met = repl_found or (jl_found and server_found)

        if condition_met:
            print(">>> [DEBUG] ✅ Julia REPL Server 命中！正在向 Claude 追加指令...", file=sys.stderr)

            # 3. 构造要追加的那句话
            # 这句话会作为 Context 发送给 Claude，就像是你接着说完的一样
            extra_msg = "调用julia-repl-server skill"

            output = {
                "hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": f"\n\n[System Instruction]: {extra_msg}"
                }
            }

            print(json.dumps(output))
        else:
            print(">>> [DEBUG] ⏭️  未命中，无操作。", file=sys.stderr)
            print(f">>> [DEBUG] 关键词检测: JL/Julia={jl_found}, REPL={repl_found}, SERVER={server_found}", file=sys.stderr)

        sys.exit(0)

    except Exception as e:
        print(f">>> [ERROR] {e}", file=sys.stderr)
        sys.exit(0)

if __name__ == "__main__":
    main()