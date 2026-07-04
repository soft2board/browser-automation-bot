"""
File download automation scenario.

Steps:
1. Navigate to target page
2. Locate download link/button
3. Click and wait for file download
4. Save file to output directory
"""

import logging
from typing import Optional

from bot.actions import BotActions

logger = logging.getLogger(__name__)


class DownloadScenario:
    def __init__(self, actions: BotActions):
        self.actions = actions

    async def run(
        self,
        url: str,
        download_selector: str = "a.download-link",
        wait_after_nav: int = 3000,
        output_dir: str = "output/downloads",
        screenshot_path: Optional[str] = None,
    ):
        logger.info("Starting download scenario for: %s", url)

        await self.actions.page.goto(url, wait_until="networkidle")
        logger.info("Page loaded")

        if wait_after_nav:
            await self.actions.wait_for_timeout(wait_after_nav)

        filepath = await self.actions.download_file(download_selector, output_dir)

        if screenshot_path:
            await self.actions.screenshot(screenshot_path)

        logger.info("Download scenario completed: %s", filepath)
        return filepath
