import io
from playwright.async_api import async_playwright
from PIL import Image
class R:
    async def __aenter__(self):
        self.p=await async_playwright().start()
        self.b=await self.p.chromium.launch(executable_path="/usr/bin/google-chrome")
        self.pg=await self.b.new_page(viewport={"width":64,"height":64},device_scale_factor=1)
        return self
    async def __aexit__(self,*a):
        await self.b.close(); await self.p.stop()
    async def svg(self,svg,w,h,bg=None):
        """Rasterise an SVG string at exactly w x h pixels (transparent unless bg given)."""
        await self.pg.set_viewport_size({"width":w,"height":h})
        await self.pg.set_content(f"<body style='margin:0;background:{bg or 'transparent'}'><div style='width:{w}px;height:{h}px'>{svg.replace('<svg ','<svg width=%d height=%d '%(w,h),1)}</div></body>")
        png=await self.pg.screenshot(omit_background=bg is None,clip={"x":0,"y":0,"width":w,"height":h})
        return Image.open(io.BytesIO(png)).convert("RGBA")
    async def html(self,html,w,h,dsf=1,path=None,full=False):
        pg=await self.b.new_page(viewport={"width":w,"height":h},device_scale_factor=dsf)
        await pg.set_content(html); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
        png=await pg.screenshot(path=path,full_page=full); await pg.close(); return png
