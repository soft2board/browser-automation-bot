"""
Login automation scenario.

Steps:
1. Navigate to login page
2. Fill username/email
3. Fill password
4. Click login button
5. Wait for dashboard/profile page
6. Take screenshot
"""

import logging
from typing import Optional

from bot.actions import BotActions

logger = logging.getLogger(__name__)


class LoginScenario:
    def __init__(self, actions: BotActions):
        self.actions = actions

    async def run(
        self,
        url: str,
        username_field: str = "#username",
        password_field: str = "#password",
        login_button: str = "button[type='submit']",
        success_selector: str = ".dashboard",
        username: str = "",
        password: str = "",
        screenshot_path: Optional[str] = None,
    ):
        logger.info("Starting login scenario for: %s", url)

        await self.actions.page.goto(url, wait_until="networkidle")
        logger.info("Page loaded")

        await self.actions.fill(username_field, username)
        await self.actions.fill(password_field, password)

        await self.actions.click(login_button)
        logger.info("Login form submitted")

        try:
            await self.actions.wait_for_selector(success_selector, timeout=15000)
            logger.info("Login successful - dashboard detected")
        except Exception:
            logger.warning("Success selector '%s' not found after login", success_selector)
            current_url = self.actions.page.url
            logger.info("Current URL after login: %s", current_url)

        if screenshot_path:
            await self.actions.screenshot(screenshot_path)

        logger.info("Login scenario completed")
        return self.actions.page.url
