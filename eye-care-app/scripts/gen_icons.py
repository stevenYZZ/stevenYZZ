#!/usr/bin/env python3
"""生成护眼 App 的图标（一个简单的"眼睛"图案），纯标准库，无需任何依赖。

用法：
    python3 scripts/gen_icons.py

会生成：
    app-icon.png                 (1024，源图，可用 `npm run tauri icon app-icon.png` 生成全平台图标)
    src-tauri/icons/32x32.png
    src-tauri/icons/128x128.png
    src-tauri/icons/128x128@2x.png
    src-tauri/icons/icon.png     (512)
"""
import math
import os
import struct
import zlib

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def write_png(path: str, w: int, h: int, rgba: bytes) -> None:
    def chunk(typ: bytes, data: bytes) -> bytes:
        body = typ + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)  # 8-bit RGBA
    raw = bytearray()
    for y in range(h):
        raw.append(0)  # filter type 0 (none)
        raw.extend(rgba[y * w * 4:(y + 1) * w * 4])
    idat = zlib.compress(bytes(raw), 9)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", ihdr))
        f.write(chunk(b"IDAT", idat))
        f.write(chunk(b"IEND", b""))


def render(n: int) -> bytes:
    """画一个圆角方块底 + 白色眼形 + 虹膜 + 瞳孔。带简单 2x2 超采样抗锯齿。"""
    bg = (31, 157, 143)      # 青绿
    white = (245, 250, 250)
    iris = (40, 90, 120)
    pupil = (20, 28, 34)

    cx = cy = n / 2
    r = n * 0.22             # 圆角半径
    eye_w = n * 0.34         # 眼形半宽
    eye_h = n * 0.20         # 眼形半高
    iris_r = n * 0.13
    pupil_r = n * 0.06

    px = bytearray(n * n * 4)
    ss = 2                   # 超采样
    for y in range(n):
        for x in range(n):
            ar = ag = ab = aa = 0
            for sy in range(ss):
                for sx in range(ss):
                    fx = x + (sx + 0.5) / ss
                    fy = y + (sy + 0.5) / ss
                    dx = max(abs(fx - cx) - (cx - r), 0)
                    dy = max(abs(fy - cy) - (cy - r), 0)
                    if math.hypot(dx, dy) <= r:
                        nx = (fx - cx) / eye_w
                        ny = (fy - cy) / eye_h
                        if nx * nx + ny * ny <= 1.0:
                            d = math.hypot(fx - cx, fy - cy)
                            col = pupil if d <= pupil_r else iris if d <= iris_r else white
                        else:
                            col = bg
                        ar += col[0]; ag += col[1]; ab += col[2]; aa += 255
            samples = ss * ss
            i = (y * n + x) * 4
            px[i] = ar // samples
            px[i + 1] = ag // samples
            px[i + 2] = ab // samples
            px[i + 3] = aa // samples
    return bytes(px)


def main() -> None:
    targets = {
        os.path.join(HERE, "app-icon.png"): 1024,
        os.path.join(HERE, "src-tauri", "icons", "icon.png"): 512,
        os.path.join(HERE, "src-tauri", "icons", "128x128@2x.png"): 256,
        os.path.join(HERE, "src-tauri", "icons", "128x128.png"): 128,
        os.path.join(HERE, "src-tauri", "icons", "32x32.png"): 32,
    }
    for path, size in targets.items():
        write_png(path, size, size, render(size))
        print(f"wrote {os.path.relpath(path, HERE)} ({size}x{size})")


if __name__ == "__main__":
    main()
