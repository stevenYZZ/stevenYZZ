# 👁 护眼提醒 App（Tauri v2）

一个常驻 **菜单栏** 的 Mac 护眼提醒小应用，用来练习 vibe coding：

- 菜单栏托盘图标，点开有「显示窗口 / 退出」菜单；
- 主窗口里有倒计时进度环、开始/暂停/重置、可调提醒间隔（默认 20 分钟）；
- 到点弹一条 macOS 系统通知，遵循 **20-20-20 护眼法则**；
- 关闭窗口不退出，App 继续在后台计时。

技术栈：**Tauri v2**（Rust 后端负责托盘 + 系统集成，前端用原生 HTML/CSS/JS，无打包器）。

## 目录结构

```
eye-care-app/
├── package.json              # 只依赖 @tauri-apps/cli
├── app-icon.png              # 1024 源图标（可重新生成全平台图标）
├── scripts/gen_icons.py      # 纯 Python 图标生成器（无依赖）
├── src/                      # 前端（窗口界面）
│   ├── index.html
│   ├── styles.css
│   └── main.js               # 倒计时 + 通知逻辑
└── src-tauri/                # Rust 后端
    ├── Cargo.toml
    ├── build.rs
    ├── tauri.conf.json       # Tauri 配置（窗口、图标、withGlobalTauri）
    ├── capabilities/default.json
    ├── icons/                # 图标（已生成 PNG）
    └── src/{main.rs, lib.rs} # 托盘 + 窗口事件
```

## 在 Mac 上运行（前提）

1. 装好 [Rust](https://www.rust-lang.org/tools/install) 和 [Node.js](https://nodejs.org/)。
   Tauri 还需要 Xcode Command Line Tools：`xcode-select --install`。
2. 装依赖：
   ```bash
   cd eye-care-app
   npm install
   ```
3. 开发模式运行（会自动编译 Rust 并打开窗口）：
   ```bash
   npm run dev
   ```
   首次会下载并编译 Rust 依赖，稍慢，属正常现象。

> 通知权限：第一次到点提醒时，macOS 会询问是否允许「EyeCare」发送通知，点允许即可。
> 也可去「系统设置 → 通知」里手动开启。

## 打包成可双击的 .app

```bash
npm run build
```
产物在 `src-tauri/target/release/bundle/` 下。

> 打包需要完整的平台图标（含 `.icns`/`.ico`）。生成方法：
> ```bash
> npm run tauri icon app-icon.png
> ```
> 这会用根目录的 `app-icon.png` 生成 `src-tauri/icons/` 下所有平台图标。

## 重新生成图标（可选）

想换图标，改 `scripts/gen_icons.py` 里的颜色/图形，或直接替换 `app-icon.png`，然后：
```bash
python3 scripts/gen_icons.py        # 重新生成项目内的 PNG
npm run tauri icon app-icon.png     # 生成全平台图标（含 icns/ico）
```

## 可以继续练手的方向（vibe coding 迭代）

- **全屏休息遮罩**：到点时新建一个全屏窗口，强制看远处 20 秒后才关闭；
- **离开自动暂停**：检测系统空闲时间，人不在电脑前就暂停计时；
- **开机自启**：接入 `tauri-plugin-autostart`；
- **设置持久化到后端**：现在间隔存在浏览器 localStorage，可改为用 Rust + 配置文件保存；
- **托盘标题显示倒计时**：把剩余时间实时显示在菜单栏图标旁边；
- **音效/语音提醒**：到点同时播放提示音或语音播报。
