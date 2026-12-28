import os
import platform as pl
import shutil
from typing import Generator, Any

import pytest
import requests
from dotenv import load_dotenv

from get_gecko_driver import constants
from get_gecko_driver.enums import Platform

load_dotenv()


@pytest.fixture(scope="session")
def resources() -> Generator[dict[str, str], Any, None]:
    latest_version = ""
    if env_latest_version := os.getenv("LATEST_VERSION"):
        latest_version = env_latest_version
    else:
        for _ in range(5):
            res_releases_latest = requests.get(
                "https://api.github.com/repos/mozilla/geckodriver/releases/latest",
            )
            if res_releases_latest.status_code != 200:
                continue
            try:
                latest_version: str = res_releases_latest.json()["name"]
            except KeyError:
                continue
            break
        if not latest_version:
            raise Exception("Could not fetch latest version")

    if env_random_version := os.getenv("RANDOM_VERSION"):
        random_version = env_random_version
    else:
        random_version = "0.32.0"

    platform_system = pl.system()
    if platform_system == "Windows":
        filename = "geckodriver.exe"
        filename_compressed = "win64.zip"
        latest_version_url = constants.DOWNLOAD_URL.format(
            latest_version,
            latest_version,
            Platform.win64.value + ".zip",
        )
        random_version_url = constants.DOWNLOAD_URL.format(
            random_version,
            random_version,
            Platform.win64.value + ".zip",
        )
    elif platform_system == "Linux":
        filename = "geckodriver"
        filename_compressed = "linux64.tar.gz"
        latest_version_url = constants.DOWNLOAD_URL.format(
            latest_version,
            latest_version,
            Platform.linux64.value + ".tar.gz",
        )
        random_version_url = constants.DOWNLOAD_URL.format(
            random_version,
            random_version,
            Platform.linux64.value + ".tar.gz",
        )
    elif platform_system == "Darwin":
        filename = "geckodriver"
        filename_compressed = "macos.tar.gz"
        latest_version_url = constants.DOWNLOAD_URL.format(
            latest_version,
            latest_version,
            Platform.macos.value + ".tar.gz",
        )
        random_version_url = constants.DOWNLOAD_URL.format(
            random_version,
            random_version,
            Platform.macos.value + ".tar.gz",
        )
    else:
        raise Exception("Unsupported platform")

    yield {
        "latest_version": latest_version,
        "latest_version_url": latest_version_url,
        "random_version": random_version,
        "random_version_url": random_version_url,
        "filename": filename,
        "filename_compressed": filename_compressed,
    }


@pytest.fixture(scope="function", autouse=True)
def cleanup():

    yield

    try:
        shutil.rmtree("geckodriver")
    except (FileNotFoundError, PermissionError):
        pass
    try:
        shutil.rmtree("webdriver")
    except (FileNotFoundError, PermissionError):
        pass
    try:
        shutil.rmtree("mydir1")
    except (FileNotFoundError, PermissionError):
        pass
