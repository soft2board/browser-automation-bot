#!/usr/bin/env python3
import argparse
import logging
import sys

from bot.actions import BotActions
from bot.browser import BotBrowser
from config import config
from scenarios.login import LoginScenario
from scenarios.download import DownloadScenario

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("main")


async def run_login(args):
    async with BotBrowser(**config.browser_kwargs) as browser:
        actions = BotActions(browser.page)
        scenario = LoginScenario(actions)
        url = await scenario.run(
            url=args.url,
            username_field=args.username_field or "#username",
            password_field=args.password_field or "#password",
            login_button=args.login_button or "button[type='submit']",
            success_selector=args.success_selector or ".dashboard",
            username=args.username,
            password=args.password,
            screenshot_path=args.screenshot,
        )
        logger.info("Final URL: %s", url)


async def run_download(args):
    async with BotBrowser(**config.browser_kwargs) as browser:
        actions = BotActions(browser.page)
        scenario = DownloadScenario(actions)
        filepath = await scenario.run(
            url=args.url,
            download_selector=args.download_selector or "a.download-link",
            output_dir=args.output_dir or "output/downloads",
            screenshot_path=args.screenshot,
        )
        logger.info("Downloaded: %s", filepath)


async def run_custom(args):
    async with BotBrowser(**config.browser_kwargs) as browser:
        actions = BotActions(browser.page)
        logger.info("Navigating to: %s", args.url)
        await browser.navigate(args.url)
        screenshot_path = f"{config.screenshot_dir}/custom_{args.name}.png"
        await actions.screenshot(screenshot_path)
        logger.info("Screenshot saved: %s", screenshot_path)


def main():
    parser = argparse.ArgumentParser(description="Browser Automation Bot")
    subparsers = parser.add_subparsers(dest="command", required=True)

    login_parser = subparsers.add_parser("login", help="Automate login")
    login_parser.add_argument("--url", required=True)
    login_parser.add_argument("--username", required=True)
    login_parser.add_argument("--password", required=True)
    login_parser.add_argument("--username-field", default="#username")
    login_parser.add_argument("--password-field", default="#password")
    login_parser.add_argument("--login-button", default="button[type='submit']")
    login_parser.add_argument("--success-selector", default=".dashboard")
    login_parser.add_argument("--screenshot")

    download_parser = subparsers.add_parser("download", help="Download a file")
    download_parser.add_argument("--url", required=True)
    download_parser.add_argument("--download-selector", default="a.download-link")
    download_parser.add_argument("--output-dir", default="output/downloads")
    download_parser.add_argument("--screenshot")

    custom_parser = subparsers.add_parser("custom", help="Custom navigation + screenshot")
    custom_parser.add_argument("--url", required=True)
    custom_parser.add_argument("--name", default="default")
    custom_parser.add_argument("--no-headless", action="store_true")

    args = parser.parse_args()

    import asyncio

    if getattr(args, "no_headless", False):
        config.headless = False

    if args.command == "login":
        asyncio.run(run_login(args))
    elif args.command == "download":
        asyncio.run(run_download(args))
    elif args.command == "custom":
        asyncio.run(run_custom(args))


if __name__ == "__main__":
    main()
