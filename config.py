import os
from typing import Optional


class Config:
    headless: bool = os.getenv("BOT_HEADLESS", "true").lower() == "true"
    slow_mo: int = int(os.getenv("BOT_SLOW_MO", "0"))
    timeout: int = int(os.getenv("BOT_TIMEOUT", "30000"))

    viewport_width: int = int(os.getenv("BOT_VIEWPORT_WIDTH", "1280"))
    viewport_height: int = int(os.getenv("BOT_VIEWPORT_HEIGHT", "720"))

    record_video: bool = os.getenv("BOT_RECORD_VIDEO", "false").lower() == "true"

    proxy_host: Optional[str] = os.getenv("BOT_PROXY_HOST")
    proxy_port: Optional[int] = (
        int(os.getenv("BOT_PROXY_PORT")) if os.getenv("BOT_PROXY_PORT") else None
    )

    screenshot_dir: str = os.getenv("BOT_SCREENSHOT_DIR", "output/screenshots")
    video_dir: str = os.getenv("BOT_VIDEO_DIR", "output/videos")

    @property
    def proxy(self) -> Optional[dict]:
        if not self.proxy_host:
            return None
        return {
            "server": f"http://{self.proxy_host}:{self.proxy_port}",
        }

    @property
    def viewport(self) -> dict:
        return {"width": self.viewport_width, "height": self.viewport_height}

    @property
    def browser_kwargs(self) -> dict:
        return {
            "headless": self.headless,
            "slow_mo": self.slow_mo,
            "proxy": self.proxy,
            "viewport": self.viewport,
            "record_video": self.record_video,
            "video_dir": self.video_dir,
        }


config = Config()
