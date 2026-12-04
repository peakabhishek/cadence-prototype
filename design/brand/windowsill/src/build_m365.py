import asyncio, os, io
from lib import *; from render import R
from build_logos import tile
from PIL import Image
K="kit"; os.makedirs(f"{K}/m365",exist_ok=True)
async def main():
    async with R() as r:
        s,(w,h)=lockup_svg(LEAF_DEEP,LEAF_DEEP,TERRA); lw=round(36*w/h)
        lk=await r.svg(s,lw,36)
        for name in ("banner-logo-245x36","header-logo-245x36"):
            c=Image.new("RGBA",(245,36),(0,0,0,0)); c.paste(lk,((245-lw)//2,0),lk); c.save(f"{K}/m365/{name}.png",optimize=True)
        (await r.svg(tile(),240,240,bg=LEAF)).convert("RGB").save(f"{K}/m365/square-logo-240.png",optimize=True)
        Image.open(f"{K}/icons/favicon-32.png").save(f"{K}/m365/favicon-32.png",optimize=True)
    for f in sorted(os.listdir(f"{K}/m365")): print(f, os.path.getsize(f"{K}/m365/{f}"),"bytes")
asyncio.run(main())
