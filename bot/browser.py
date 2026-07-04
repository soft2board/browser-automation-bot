import asyncio
import logging
from pathlib import Path
from typing import Optional

from playwright.async_api import async_playwright, Browser, Page

logger = logging.getLogger(__name__)


class BotBrowser:
    def __init__(
        self,
        headless: bool = True,
        slow_mo: int = 0,
        proxy: Optional[dict] = None,
        viewport: Optional[dict] = None,
        user_agent: Optional[str] = None,
        record_video: bool = False,
        video_dir: str = "output/videos",
    ):
        self.headless = headless
        self.slow_mo = slow_mo
        self.proxy = proxy
        self.viewport = viewport or {"width": 1280, "height": 720}
        self.user_agent = user_agent
        self.record_video = record_video
        self.video_dir = video_dir
        self._browser: Optional[Browser] = None
        self._context = None
        self._page: Optional[Page] = None

    async def __aenter__(self):
        await self.start()
        return self

    async def __aexit__(self, *args):
        await self.stop()

    async def start(self):
        logger.info("Starting browser (headless=%s)", self.headless)
        self._playwright = await async_playwright().start()
        launch_options = {
            "headless": self.headless,
            "slow_mo": self.slow_mo,
        }
        if self.proxy:
            launch_options["proxy"] = self.proxy

        self._browser = await self._playwright.chromium.launch(**launch_options)

        context_options = {
            "viewport": self.viewport,
            "no_viewport": False,
        }
        if self.user_agent:
            context_options["user_agent"] = self.user_agent
        if self.record_video:
            Path(self.video_dir).mkdir(parents=True, exist_ok=True)
            context_options["record_video_dir"] = self.video_dir

        self._context = await self._browser.new_context(**context_options)
        self._page = await self._context.new_page()
        logger.info("Browser started")

    async def stop(self):
        if self._context:
            await self._context.close()
        if self._browser:
            await self._browser.close()
        if self._playwright:
            await self._playwright.stop()
        logger.info("Browser stopped")

    @property
    def page(self) -> Page:
        assert self._page is not None, "Browser not started"
        return self._page

    async def navigate(self, url: str, timeout: int = 30000, wait_until: str = "load"):
        logger.info("Navigating to: %s", url)
        await self.page.goto(url, timeout=timeout, wait_until=wait_until)
        logger.info("Page loaded: %s", self.page.url)
        return self.page.url

    async def close_page(self):
        if self._page:
            await self._page.close()
            self._page = None

    async def new_page(self):
        self._page = await self._context.new_page()
        return self._page
