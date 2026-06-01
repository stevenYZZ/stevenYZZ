# 👁 Mac 护眼提醒（Eye-Care Reminder）

每隔 **20 分钟**，自动在 macOS 上弹出一条系统通知，提醒你休息眼睛、起身活动。
遵循护眼界公认的 **20-20-20 法则**：每 20 分钟，远眺 20 英尺（约 6 米）外的物体 20 秒。

完全使用 macOS 自带能力（`osascript` 通知 + `launchd` 定时器），**无需安装任何依赖**，
后台常驻、开机自动运行，不用一直开着终端。

## 快速开始

```bash
cd eye-care-reminder
bash install.sh
```

装好后会立刻生效。想马上看看通知长什么样：

```bash
bash reminder.sh
```

> 第一次弹通知时，如果系统询问通知权限，请到「系统设置 → 通知」里允许
> **Script Editor / osascript**（或终端）发送通知，否则可能看不到。

## 卸载

```bash
bash uninstall.sh
```

## 自定义

### 改提醒间隔
编辑 `com.eyecare.reminder.plist` 里的 `StartInterval`（单位：秒）。
例如 `1800` = 30 分钟。改完重新运行 `bash install.sh` 即可。

### 改提醒文案 / 声音
运行脚本时可用环境变量覆盖，或直接改 `reminder.sh` 顶部默认值：

| 变量 | 含义 | 默认值 |
| --- | --- | --- |
| `EYECARE_TITLE` | 通知标题 | `👁 护眼提醒` |
| `EYECARE_MESSAGE` | 通知内容 | 提醒起身活动并远眺 |
| `EYECARE_SOUND` | 通知声音名（留空则静音） | `Glass` |

### 想要语音播报
打开 `reminder.sh`，取消最后一行 `say` 的注释，可让 Mac 念出来提醒（更难被忽略）。

## 工作原理

- `reminder.sh`：调用 `osascript` 弹一条系统通知。
- `com.eyecare.reminder.plist`：一个 macOS **LaunchAgent**，用 `StartInterval` 让系统
  每 1200 秒（20 分钟）跑一次脚本。
- `install.sh`：把脚本绝对路径写进 plist，复制到 `~/Library/LaunchAgents/`，
  并用 `launchctl load` 启动。

## 排查

- 看不到通知：检查「系统设置 → 通知」权限；或先手动跑 `bash reminder.sh` 验证。
- 看运行日志：`cat /tmp/eyecare.out.log /tmp/eyecare.err.log`
- 确认已加载：`launchctl list | grep eyecare`
