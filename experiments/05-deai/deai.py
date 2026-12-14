"""AI臭さ除去: 生成画像をアナログ寄りに加工する。
色数削減(ポスタライズ)・彩度調整・フィルムグレイン・微細なぼかしと再シャープで、
過剰な描き込みと発光感を抑える。

使い方: python3 deai.py 入力画像 出力画像
透明部分は白背景に合成されます。出力ファイルはグレインの分、入力より大きくなることがあります。
"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance


def deai(src, dst, colors=48, grain=10, saturation=0.88):
    with Image.open(src) as opened:
        if opened.mode in ("RGBA", "LA", "P"):
            rgba = opened.convert("RGBA")
            background = Image.new("RGB", rgba.size, (255, 255, 255))
            background.paste(rgba, mask=rgba.split()[-1])
            im = background
        else:
            im = opened.convert("RGB")
    # 微細なディテールを落とす
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    # 色数を絞ってベタ塗り寄りに
    im = im.quantize(colors=colors, method=Image.MEDIANCUT).convert("RGB")
    im = ImageEnhance.Color(im).enhance(saturation)
    im = ImageEnhance.Contrast(im).enhance(1.04)
    # フィルムグレイン
    arr = np.asarray(im).astype(np.int16)
    noise = np.random.default_rng(7).normal(0, grain, arr.shape[:2])[..., None]
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    out = Image.fromarray(arr).filter(
        ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    if dst.lower().endswith((".jpg", ".jpeg")):
        out.save(dst, quality=92)
    else:
        out.save(dst)
    print(dst, out.size)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("使い方: python3 deai.py 入力画像 出力画像", file=sys.stderr)
        raise SystemExit(2)
    deai(sys.argv[1], sys.argv[2])
