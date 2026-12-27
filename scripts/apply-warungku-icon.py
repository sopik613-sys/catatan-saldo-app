from pathlib import Path
from PIL import Image

icon_src = Path("assets/icon.png")
if not icon_src.exists():
    print("SKIP_ICON: assets/icon.png not found")
    raise SystemExit(0)

src = Image.open(icon_src).convert("RGBA")
res_root = Path("android/app/src/main/res")

for folder, px in {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}.items():
    out = res_root / folder
    out.mkdir(parents=True, exist_ok=True)
    im = src.resize((px, px), Image.Resampling.LANCZOS)
    im.save(out / "ic_launcher.png", "PNG")
    im.save(out / "ic_launcher_round.png", "PNG")

for folder, px in {
    "mipmap-mdpi": 108,
    "mipmap-hdpi": 162,
    "mipmap-xhdpi": 216,
    "mipmap-xxhdpi": 324,
    "mipmap-xxxhdpi": 432,
}.items():
    out = res_root / folder
    src.resize((px, px), Image.Resampling.LANCZOS).save(out / "ic_launcher_foreground.png", "PNG")

bg = res_root / "values/ic_launcher_background.xml"
bg.parent.mkdir(parents=True, exist_ok=True)
bg.write_text(
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<resources><color name="ic_launcher_background">#F5F2EE</color></resources>\n',
    encoding="utf-8",
)
print("APPLIED_WARUNGKU_ICON")
