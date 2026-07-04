import asyncio
import logging
from pathlib import Path
from typing import Optional

from playwright.async_api import Page

logger = logging.getLogger(__name__)


class BotActions:
    def __init__(self, page: Page):
        self.page = page

    async def screenshot(self, path: str, full_page: bool = True):
        filepath = Path(path)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        await self.page.screenshot(path=str(filepath), full_page=full_page)
        logger.info("Screenshot: %s", filepath)
        return str(filepath)

    async def click(self, selector: str, timeout: int = 10000):
        logger.info("Click: %s", selector)
        await self.page.click(selector, timeout=timeout)

    async def fill(self, selector: str, value: str, timeout: int = 10000):
        logger.info("Fill %s = '%s'", selector, value[:20])
        await self.page.fill(selector, value, timeout=timeout)

    async def type_text(self, selector: str, text: str, delay: int = 50):
        logger.info("Type %s = '%s'", selector, text[:20])
        await self.page.type(selector, text, delay=delay)

    async def select_option(self, selector: str, value: str):
        logger.info("Select %s = '%s'", selector, value)
        await self.page.select_option(selector, value)

    async def wait_for_selector(self, selector: str, timeout: int = 10000, state: str = "visible"):
        logger.info("Wait for: %s", selector)
        await self.page.wait_for_selector(selector, timeout=timeout, state=state)

    async def wait_for_navigation(self, timeout: int = 30000):
        logger.info("Waiting for navigation...")
        await self.page.wait_for_load_state("networkidle", timeout=timeout)

    async def wait_for_timeout(self, ms: int = 1000):
        await asyncio.sleep(ms / 1000)

    async def get_text(self, selector: str) -> Optional[str]:
        element = await self.page.query_selector(selector)
        if element:
            return await element.inner_text()
        return None

    async def get_attribute(self, selector: str, attr: str) -> Optional[str]:
        element = await self.page.query_selector(selector)
        if element:
            return await element.get_attribute(attr)
        return None

    async def is_visible(self, selector: str) -> bool:
        return await self.page.is_visible(selector)

    async def download_file(self, selector: str, download_dir: str = "output/downloads") -> Optional[str]:
        Path(download_dir).mkdir(parents=True, exist_ok=True)

        async with self.page.expect_download() as download_info:
            await self.click(selector)

        download = await download_info.value
        filepath = str(Path(download_dir) / download.suggested_filename)
        await download.save_as(filepath)
        logger.info("Downloaded: %s", filepath)
        return filepath

    async def handle_dialog(self, accept: bool = True):
        async def _handle(dialog):
            if accept:
                await dialog.accept()
            else:
                await dialog.dismiss()

        self.page.on("dialog", _handle)

    async def evaluate(self, script: str):
        return await self.page.evaluate(script)

    async def scroll_to(self, selector: str):
        await self.page.evaluate(f"document.querySelector('{selector}')?.scrollIntoView()")
        await asyncio.sleep(0.5)

    async def upload_file(self, selector: str, file_path: str):
        logger.info("Upload file: %s", file_path)
        await self.page.set_input_files(selector, file_path)
