#!/bin/bash
#
# 安装护眼提醒：把 LaunchAgent 注册到 macOS，每 20 分钟提醒一次。
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LABEL="com.eyecare.reminder"
AGENTS_DIR="$HOME/Library/LaunchAgents"
PLIST_DEST="$AGENTS_DIR/$LABEL.plist"

chmod +x "$SCRIPT_DIR/reminder.sh"
mkdir -p "$AGENTS_DIR"

# 把模板里的占位符替换成脚本真实绝对路径，生成最终 plist
sed "s|__SCRIPT_PATH__|$SCRIPT_DIR/reminder.sh|g" \
    "$SCRIPT_DIR/com.eyecare.reminder.plist" > "$PLIST_DEST"

# 先卸载旧的（如果有），再加载新的
launchctl unload "$PLIST_DEST" 2>/dev/null || true
launchctl load "$PLIST_DEST"

echo "✅ 护眼提醒已安装并启动，每 20 分钟提醒一次。"
echo "   想立即测试一次：bash \"$SCRIPT_DIR/reminder.sh\""
echo "   卸载：bash \"$SCRIPT_DIR/uninstall.sh\""
