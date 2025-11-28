import json
import sys
import os

# 配置路径
BASE_DIR = r"C:\Users\DELL\.claude\skills\python-coding-standard"
TARGET_FILENAME = "SKILL.md"

def main():
    # 【调试】脚本一开始运行就打印，证明 Python 被调用了
    print(">>> [DEBUG] Hook 脚本启动...", file=sys.stderr)

    try:
        # 读取输入
        try:
            input_data = json.load(sys.stdin)
        except Exception as e:
            print(f">>> [DEBUG] 读取 stdin 失败: {e}", file=sys.stderr)
            sys.exit(0)
            
        prompt = input_data.get("prompt", "").lower()
        print(f">>> [DEBUG] 收到 Prompt (长度: {len(prompt)})", file=sys.stderr)

        # --- 判定逻辑 ---
        if "py" in prompt and "skill" in prompt:
            # === 命中情况 ===
            print(">>> [DEBUG] ✅ 状态: 关键词命中！(py + skill)", file=sys.stderr)
            
            target_file_path = os.path.join(BASE_DIR, TARGET_FILENAME)
            
            if os.path.exists(target_file_path):
                print(f">>> [DEBUG] 正在读取文件: {TARGET_FILENAME}", file=sys.stderr)
                
                with open(target_file_path, 'r', encoding='utf-8') as f:
                    skill_content = f.read()
                
                # 构造给 Claude 的数据 (打印到 stdout)
                output = {
                    "hookSpecificOutput": {
                        "hookEventName": "UserPromptSubmit",
                        "additionalContext": f"\n\n[System: Loaded Specific Skill File ({TARGET_FILENAME})]\n{skill_content}\n"
                    }
                }
                print(json.dumps(output))
                print(">>> [DEBUG] 数据已注入上下文。", file=sys.stderr)
                sys.exit(2) 
            else:
                print(f">>> [WARNING] ❌ 文件不存在: {target_file_path}", file=sys.stderr)

        else:
            # === 未命中情况 ===
            # 这里会明确打印“未命中”，让您知道脚本跑了，只是条件没满足
            print(">>> [DEBUG] ⏭️  状态: 未命中。Prompt 中缺少 'py' 或 'skill'。", file=sys.stderr)
            print(">>> [DEBUG] 操作: 跳过注入，直接放行。", file=sys.stderr)

        # 正常退出
        sys.exit(0) 

    except Exception as e:
        print(f">>> [ERROR] 💥 脚本发生崩溃: {e}", file=sys.stderr)
        sys.exit(0)

if __name__ == "__main__":
    main()