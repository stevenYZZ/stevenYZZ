#!/bin/bash
#
# 护眼提醒脚本（20-20-20 法则）
# 每次运行会弹出一条 macOS 系统通知，提醒你休息眼睛 + 起身活动。
#
# 可通过环境变量自定义文案：
#   EYECARE_TITLE   通知标题
#   EYECARE_MESSAGE 通知内容
#   EYECARE_SOUND   通知声音（系统声音名，留空则静音）

TITLE="${EYECARE_TITLE:-👁 护眼提醒}"
MESSAGE="${EYECARE_MESSAGE:-该休息一下啦！请起身活动 20 秒，并远眺 20 英尺（约 6 米）外的物体。}"
SOUND="${EYECARE_SOUND:-Glass}"

if [ -n "$SOUND" ]; then
    osascript -e "display notification \"$MESSAGE\" with title \"$TITLE\" sound name \"$SOUND\""
else
    osascript -e "display notification \"$MESSAGE\" with title \"$TITLE\""
fi

# 如果想要"语音播报"提醒（更难被忽略），取消下面这行的注释：
# say -v Tingting "该休息一下啦，请起身活动并远眺一下"
