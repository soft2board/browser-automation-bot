import logging
from pathlib import Path
from typing import Optional

from playwright.async_api import BrowserContext

logger = logging.getLogger(__name__)


class VideoRecorder:
    def __init__(self, context: BrowserContext, output_dir: str = "output/videos"):
        self.context = context
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    async def start_recording(self):
        logger.info("Video recording is handled via browser context options.")
        logger.info("Set record_video=True when creating BotBrowser.")

    async def stop_and_save(self, filename: str = "recording.webm") -> Optional[str]:
        page = self.context.pages[0] if self.context.pages else None
        if not page:
            logger.warning("No page to stop recording")
            return None

        video = await page.video()
        if not video:
            logger.warning("No video recorded")
            return None

        filepath = self.output_dir / filename
        await video.save_as(str(filepath))
        logger.info("Video saved: %s", filepath)
        return str(filepath)

    async def get_video_path(self) -> Optional[str]:
        page = self.context.pages[0] if self.context.pages else None
        if not page:
            return None
        video = await page.video()
        if video:
            return await video.path()
        return None
