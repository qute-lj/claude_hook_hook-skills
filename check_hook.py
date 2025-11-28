import sys

# 直接向 stderr 打印巨大的警告
print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!", file=sys.stderr)
print("!!! HOOK 成功触发了！配置是正确的！ !!!", file=sys.stderr)
print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!", file=sys.stderr)

# exit(2) 会强制告诉 Claude：“拦截这个消息，不要发给 AI”
sys.exit(2)