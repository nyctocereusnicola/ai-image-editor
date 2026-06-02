"""
ai-image-editor: Local image utilities (platform-independent)
Run locally: python image_tools.py <command> <args>

No AI platform dependency. Just Python + Pillow.
"""
import sys
import os
from PIL import Image


def info(image_path):
    """Get basic image info."""
    img = Image.open(image_path)
    size_kb = round(os.path.getsize(image_path) / 1024, 1)
    print(f"文件: {os.path.basename(image_path)}")
    print(f"格式: {img.format} | 模式: {img.mode}")
    print(f"尺寸: {img.width} × {img.height} px")
    print(f"比例: {round(img.width/img.height, 2)}:1")
    print(f"大小: {size_kb} KB")


def analyze(image_path):
    """Analyze colors and brightness."""
    from collections import Counter
    img = Image.open(image_path)
    if img.mode != "RGB":
        img = img.convert("RGB")

    # Brightness
    small = img.resize((100, 100))
    pixels = list(small.getdata())
    brightness = [int(0.299*r + 0.587*g + 0.114*b) for r, g, b in pixels]
    avg_b = sum(brightness) / len(brightness)

    print(f"平均亮度: {round(avg_b, 1)}/255")
    if avg_b < 85:
        print("诊断: 偏暗 — 建议提亮")
    elif avg_b > 170:
        print("诊断: 偏亮 — 建议降低亮度")
    else:
        print("诊断: 亮度适中")

    contrast = max(brightness) - min(brightness)
    print(f"对比度范围: {contrast}/255")
    if contrast < 60:
        print("诊断: 对比度偏低，画面偏灰")

    # Dominant colors
    rounded = [(r//16*16, g//16*16, b//16*16) for r, g, b in pixels]
    counter = Counter(rounded)
    print("\n主色调:")
    for (r, g, b), count in counter.most_common(5):
        pct = round(count / len(pixels) * 100, 1)
        bar = "█" * int(pct / 2)
        print(f"  #{r:02x}{g:02x}{b:02x}  {pct}% {bar}")


def resize(image_path, width=None, height=None, output=None):
    """Resize image. python image_tools.py resize img.png --width 1080 --height 1920"""
    img = Image.open(image_path)
    w = int(width) if width else None
    h = int(height) if height else None

    if w and h:
        new_size = (w, h)
    elif w:
        ratio = w / img.width
        new_size = (w, int(img.height * ratio))
    elif h:
        ratio = h / img.height
        new_size = (int(img.width * ratio), h)
    else:
        print("错误: 需要指定 --width 或 --height")
        return

    img = img.resize(new_size, Image.LANCZOS)
    out = output or f"resized_{os.path.basename(image_path)}"
    img.save(out)
    print(f"已保存: {out} ({new_size[0]}×{new_size[1]})")


def crop(image_path, left, top, right, bottom, output=None):
    """Crop image."""
    img = Image.open(image_path)
    cropped = img.crop((int(left), int(top), int(right), int(bottom)))
    out = output or f"cropped_{os.path.basename(image_path)}"
    cropped.save(out)
    print(f"已保存: {out}")


def convert(image_path, fmt, output=None):
    """Convert format. python image_tools.py convert img.jpg --fmt PNG"""
    img = Image.open(image_path)
    fmt_upper = fmt.upper()
    if fmt_upper == "JPEG" and img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    out = output or f"{os.path.splitext(image_path)[0]}.{fmt.lower()}"
    img.save(out, format=fmt_upper)
    print(f"已保存: {out}")


def pad(image_path, padding=20, color="255,255,255", output=None):
    """Add padding/border."""
    img = Image.open(image_path)
    p = int(padding)
    r, g, b = [int(x) for x in color.split(",")]
    new_w, new_h = img.width + 2*p, img.height + 2*p
    mode = "RGBA" if img.mode == "RGBA" else "RGB"
    new_img = Image.new(mode, (new_w, new_h), (r, g, b) if mode == "RGB" else (r, g, b, 255))
    new_img.paste(img, (p, p))
    out = output or f"padded_{os.path.basename(image_path)}"
    new_img.save(out)
    print(f"已保存: {out}")


# ─── CLI ───

COMMANDS = {
    "info": "python image_tools.py info <图片路径>",
    "analyze": "python image_tools.py analyze <图片路径>",
    "resize": "python image_tools.py resize <图片路径> --width 1080 --height 1920 [--output out.png]",
    "crop": "python image_tools.py crop <图片路径> --left 0 --top 0 --right 800 --bottom 600",
    "convert": "python image_tools.py convert <图片路径> --fmt PNG [--output out.png]",
    "pad": "python image_tools.py pad <图片路径> --padding 20 [--color 255,255,255]",
}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print("AI 图片工具 — 本地命令行版本\n")
        print("用法:")
        for cmd, usage in COMMANDS.items():
            print(f"  {usage}")
        sys.exit(0)

    cmd = sys.argv[1]
    args = sys.argv[2:]

    # Parse named args
    kwargs = {}
    positional = []
    i = 0
    while i < len(args):
        if args[i].startswith("--"):
            key = args[i][2:]
            if i + 1 < len(args) and not args[i+1].startswith("--"):
                kwargs[key] = args[i+1]
                i += 2
            else:
                kwargs[key] = True
                i += 1
        else:
            positional.append(args[i])
            i += 1

    try:
        if cmd == "info":
            info(positional[0])
        elif cmd == "analyze":
            analyze(positional[0])
        elif cmd == "resize":
            resize(positional[0], **kwargs)
        elif cmd == "crop":
            crop(positional[0], **kwargs)
        elif cmd == "convert":
            convert(positional[0], **kwargs)
        elif cmd == "pad":
            pad(positional[0], **kwargs)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)
