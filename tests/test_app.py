import os
import platform as pl
import shutil
import subprocess

import pytest
import requests
from dotenv import load_dotenv

from get_gecko_driver import GetGeckoDriver
from get_gecko_driver import __version__
from get_gecko_driver import constants
from get_gecko_driver.enums import Platform

load_dotenv()

NAME = "get-gecko-driver"
GECKODRIVER = "geckodriver"

if env_latest_version := os.getenv("LATEST_VERSION"):
    latest_version = env_latest_version
else:
    res_releases_latest = requests.get("https://api.github.com/repos/mozilla/geckodriver/releases/latest")
    latest_version: str = res_releases_latest.json()["name"]

if env_random_version := os.getenv("RANDOM_VERSION"):
    random_version = env_random_version
else:
    random_version = "0.32.0"

platform_system = pl.system()
if platform_system == "Windows":
    filename = "geckodriver.exe"
    filename_compressed = "win64.zip"
    latest_version_url = constants.DOWNLOAD_URL.format(latest_version, latest_version, Platform.win64.value + ".zip")
    random_version_url = constants.DOWNLOAD_URL.format(random_version, random_version, Platform.win64.value + ".zip")
elif platform_system == "Linux":
    filename = "geckodriver"
    filename_compressed = "linux64.tar.gz"
    latest_version_url = constants.DOWNLOAD_URL.format(
        latest_version, latest_version, Platform.linux64.value + ".tar.gz"
    )
    random_version_url = constants.DOWNLOAD_URL.format(
        random_version, random_version, Platform.linux64.value + ".tar.gz"
    )
elif platform_system == "Darwin":
    filename = "geckodriver"
    filename_compressed = "macos.tar.gz"
    latest_version_url = constants.DOWNLOAD_URL.format(latest_version, latest_version, Platform.macos.value + ".tar.gz")
    random_version_url = constants.DOWNLOAD_URL.format(random_version, random_version, Platform.macos.value + ".tar.gz")

# Change to the current test directory
os.chdir(os.path.dirname(__file__))


class TestApp:
    def test_latest_latest_version(self):
        completed_process = subprocess.run(
            args=[NAME, "--latest-version"],
            universal_newlines=True,
            stdout=subprocess.PIPE,
        )

        actual = str(completed_process.stdout.split()[0])
        expected = latest_version

        assert actual == expected

    def test_random_version_url(self):
        completed_process = subprocess.run(
            args=[NAME, "--version-url", random_version],
            universal_newlines=True,
            stdout=subprocess.PIPE,
        )

        actual = str(completed_process.stdout.split()[0])
        expected = random_version_url

        assert actual == expected

    def test_latest_version_url(self):
        completed_process = subprocess.run(args=[NAME, "--latest-url"], universal_newlines=True, stdout=subprocess.PIPE)

        actual = str(completed_process.stdout.split()[0])
        expected = latest_version_url

        assert actual == expected

    def test_download_latest_version_no_extract(self):
        get_driver = GetGeckoDriver()
        version = latest_version

        subprocess.run(args=[NAME, "--download-latest"], stdout=subprocess.PIPE)

        filepath = f"{get_driver._output_path(version)}/geckodriver-v{version}-{filename_compressed}"

        actual = os.path.exists(filepath)
        expected = True

        assert actual == expected

    def test_download_latest_version_extract(self):
        get_driver = GetGeckoDriver()

        subprocess.run(args=[NAME, "--download-latest", "--extract"], stdout=subprocess.PIPE)

        filepath_extracted = f"{get_driver._output_path(latest_version)}/{filename}"

        actual = os.path.exists(filepath_extracted)
        expected = True

        assert actual == expected

    def test_download_latest_version_extract_custom_path(self):
        get_driver = GetGeckoDriver()
        get_driver.download_latest_version(output_path="webdriver/bin/geckodriver", extract=True)

        actual = os.path.exists("webdriver/bin/geckodriver/" + filename)
        expected = True

        assert actual == expected

    def test_download_random_version_no_extract(self):
        get_driver = GetGeckoDriver()

        subprocess.run(args=[NAME, "--download-version", random_version], stdout=subprocess.PIPE)

        filepath = f"{get_driver._output_path(random_version)}/geckodriver-v{random_version}-{filename_compressed}"

        actual = os.path.exists(filepath)
        expected = True

        assert actual == expected

    def test_download_random_version_extract(self):
        get_driver = GetGeckoDriver()
        version = random_version

        subprocess.run(
            args=[NAME, "--download-version", version, "--extract"],
            stdout=subprocess.PIPE,
        )

        filepath_extracted = f"{get_driver._output_path(version)}/{filename}"

        actual = os.path.exists(filepath_extracted)
        expected = True

        assert actual == expected

    def test_download_random_version_extract_custom_path(self):
        get_driver = GetGeckoDriver()
        version = random_version
        get_driver.download_version(version, output_path="webdriver/bin/geckodriver", extract=True)

        actual = os.path.exists(f"webdriver/bin/geckodriver/{filename}")
        expected = True

        assert actual == expected

    def test_install(self):
        get_driver = GetGeckoDriver()
        output_path = get_driver.install()

        actual = os.path.isfile(f"{output_path}/{filename}")
        expected = True

        assert actual == expected

    def test_install_custom_path(self):
        get_driver = GetGeckoDriver()
        output_path = get_driver.install("mydir1/mydir2")

        actual_bool = os.path.isfile(f"{output_path}/{filename}")
        expected_bool = True

        assert actual_bool == expected_bool

    def test_version(self):
        completed_process = subprocess.run(args=[NAME, "--version"], universal_newlines=True, stdout=subprocess.PIPE)

        actual = completed_process.stdout.split()[0]
        expected = "v" + __version__

        assert actual == expected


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
