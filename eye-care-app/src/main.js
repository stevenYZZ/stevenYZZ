// 前端逻辑：倒计时 + 进度环 + 到点发系统通知。
// 不用打包器，直接用 Tauri 注入的全局对象 window.__TAURI__（需 withGlobalTauri=true）。

const $ = (id) => document.getElementById(id);
const timeEl = $("time");
const stateEl = $("state");
const ringEl = $("ring");
const toggleBtn = $("toggle");
const resetBtn = $("reset");
const intervalInput = $("interval");

const STORAGE_KEY = "eyecare.intervalMin";

const state = {
  intervalMin: Number(localStorage.getItem(STORAGE_KEY)) || 20,
  remaining: 0,        // 剩余秒数
  running: false,
  timer: null,
};

function totalSeconds() {
  return state.intervalMin * 60;
}

function format(sec) {
  const m = String(Math.floor(sec / 60)).padStart(2, "0");
  const s = String(sec % 60).padStart(2, "0");
  return `${m}:${s}`;
}

function render() {
  timeEl.textContent = format(state.remaining);
  stateEl.textContent = state.running ? "进行中" : "已暂停";
  toggleBtn.textContent = state.running ? "暂停" : "开始";

  const elapsed = totalSeconds() - state.remaining;
  const deg = Math.min(360, (elapsed / totalSeconds()) * 360);
  ringEl.style.background = `conic-gradient(var(--teal) ${deg}deg, #25323f ${deg}deg)`;
}

function reset() {
  state.remaining = totalSeconds();
  render();
}

function tick() {
  state.remaining -= 1;
  if (state.remaining <= 0) {
    fireBreak();
    state.remaining = totalSeconds(); // 自动进入下一轮
  }
  render();
}

function start() {
  if (state.running) return;
  if (state.remaining <= 0) state.remaining = totalSeconds();
  state.running = true;
  state.timer = setInterval(tick, 1000);
  render();
}

function pause() {
  state.running = false;
  clearInterval(state.timer);
  state.timer = null;
  render();
}

toggleBtn.addEventListener("click", () => (state.running ? pause() : start()));
resetBtn.addEventListener("click", reset);

intervalInput.addEventListener("change", () => {
  let v = Math.round(Number(intervalInput.value));
  if (!Number.isFinite(v) || v < 1) v = 1;
  if (v > 180) v = 180;
  intervalInput.value = v;
  state.intervalMin = v;
  localStorage.setItem(STORAGE_KEY, String(v));
  reset();
});

// —— 系统通知 ——
async function ensurePermission() {
  const n = window.__TAURI__?.notification;
  if (!n) return false;
  let granted = await n.isPermissionGranted();
  if (!granted) granted = (await n.requestPermission()) === "granted";
  return granted;
}

async function fireBreak() {
  try {
    const n = window.__TAURI__?.notification;
    if (n && (await ensurePermission())) {
      n.sendNotification({
        title: "👁 该休息一下啦",
        body: "远眺 20 英尺（约 6 米）外的物体 20 秒，并起身活动一下～",
      });
    }
  } catch (e) {
    console.error("通知失败：", e);
  }
}

// 初始化
intervalInput.value = state.intervalMin;
reset();
ensurePermission(); // 启动时先要一次权限，避免第一次提醒被静默
