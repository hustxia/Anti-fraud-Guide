# -*- coding: utf-8 -*-
# PNG → JPG：压平 RGBA→RGB（白底），确保 <100KB
import os
from PIL import Image

A = r'C:/Users/xiayuhong/WorkBuddy/automation-2026-11-23-12-47-00/防骗指南/assets'

for png, jpg in [('logo-square.png', 'logo-square.jpg'),
                 ('social-preview.png', 'social-preview.jpg')]:
    im = Image.open(os.path.join(A, png))
    print(png, 'mode=', im.mode, 'size=', im.size)
    if im.mode in ('RGBA', 'LA', 'P'):
        rgba = im.convert('RGBA')
        bg = Image.new('RGB', rgba.size, (255, 255, 255))
        bg.paste(rgba, mask=rgba.split()[3])
        im = bg
    else:
        im = im.convert('RGB')
    out = os.path.join(A, jpg)
    quality = 90
    im.save(out, 'JPEG', quality=quality, optimize=True)
    while os.path.getsize(out) > 100 * 1024 and quality > 40:
        quality -= 5
        im.save(out, 'JPEG', quality=quality, optimize=True)
    print(jpg, 'mode=', im.mode, 'size=', im.size,
          os.path.getsize(out), 'bytes, quality', quality)
