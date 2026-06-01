#!/bin/bash
#
# 卸载护眼提醒。
LABEL="com.eyecare.reminder"
PLIST_DEST="$HOME/Library/LaunchAgents/$LABEL.plist"

launchctl unload "$PLIST_DEST" 2>/dev/null || true
rm -f "$PLIST_DEST"

echo "🗑  护眼提醒已卸载。"
