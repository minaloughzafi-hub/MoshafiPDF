"""يولّد icon.png (إذا لم يوجد) ثم أيقونات أندرويد داخل مجلد android/."""
import os, shutil
from PIL import Image, ImageDraw

def draw_icon(s=512):
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * .22), fill="#0f766e")
    # كتاب مفتوح
    L, R, T, B, C = s * .16, s * .84, s * .30, s * .74, s * .5
    d.polygon([(L, T + s * .04), (C, T), (C, B), (L, B - s * .04)], fill="#fefce8")
    d.polygon([(R, T + s * .04), (C, T), (C, B), (R, B - s * .04)], fill="#fde68a")
    for i in range(4):
        y = T + s * (.1 + i * .08)
        d.line([(L + s * .05, y + s * .01), (C - s * .04, y - s * .005)], fill="#0f766e", width=int(s * .014))
        d.line([(C + s * .04, y - s * .005), (R - s * .05, y + s * .01)], fill="#b45309", width=int(s * .014))
    # هلال
    cx, cy, r = s * .5, s * .2, s * .075
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#fde68a")
    d.ellipse([cx - r * .6, cy - r * 1.15, cx + r * 1.2, cy + r * .75], fill="#0f766e")
    return img

if not os.path.exists("icon.png"):
    draw_icon().save("icon.png")

res = "android/app/src/main/res"
if os.path.isdir(res):
    src = Image.open("icon.png").convert("RGBA")
    for folder, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        out = f"{res}/mipmap-{folder}"
        os.makedirs(out, exist_ok=True)
        ic = src.resize((px, px), Image.LANCZOS)
        for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
            ic.save(f"{out}/{name}")
    shutil.rmtree(f"{res}/mipmap-anydpi-v26", ignore_errors=True)
    print("android icons written")
