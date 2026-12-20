from pathlib import Path
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parent.parent


def make_icon(size: int, path: Path, rounded: bool = True):
    img = Image.new('RGBA', (size, size), (24, 39, 36, 255))
    d = ImageDraw.Draw(img)

    pad = int(size * 0.07)
    bg = (34, 58, 54, 255)
    border = (215, 168, 110, 180)
    if rounded:
        d.rounded_rectangle([pad, pad, size - pad, size - pad], radius=int(size * 0.18), fill=bg, outline=border, width=max(2, size // 64))
    else:
        d.rectangle([pad, pad, size - pad, size - pad], fill=bg, outline=border, width=max(2, size // 64))

    cx, cy = size // 2, int(size * 0.48)
    r = int(size * 0.27)
    w = max(4, size // 24)
    # ring track
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(127, 198, 166, 55), width=w)
    # progress arc
    d.arc([cx - r, cy - r, cx + r, cy + r], start=225, end=90, fill=(127, 198, 166, 255), width=w)
    # hands
    d.line([cx, cy, cx, cy - int(r * 0.62)], fill=(243, 239, 232, 255), width=max(5, size // 18))
    d.line([cx, cy, cx + int(r * 0.46), cy + int(r * 0.2)], fill=(243, 239, 232, 255), width=max(5, size // 18))
    d.ellipse([cx - w, cy - w, cx + w, cy + w], fill=(215, 168, 110, 255))
    # base line
    d.line([int(size * 0.36), int(size * 0.82), int(size * 0.64), int(size * 0.82)], fill=(215, 168, 110, 255), width=max(4, size // 24))

    img.save(path)


make_icon(192, root / 'icon-192.png', rounded=False)
make_icon(512, root / 'icon-512.png', rounded=False)
make_icon(180, root / 'apple-touch-icon.png', rounded=False)
print('icons generated')
