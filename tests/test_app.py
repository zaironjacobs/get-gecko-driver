import os
import subprocess

from get_gecko_driver import GetGeckoDriver
from get_gecko_driver import __version__

NAME = "get-gecko-driver"
GECKODRIVER = "geckodriver"

# Change to the current test directory
os.chdir(os.path.dirname(__file__))


class TestApp:
    def test_latest_latest_version(self, resources):
        latest_version = resources["latest_version"]

        completed_process = subprocess.run(
            args=[NAME, "--latest-version"],
            universal_newlines=True,
            stdout=subprocess.PIPE,
        )

        actual = str(completed_process.stdout.split()[0])
        expected = latest_version

        assert actual == expected

    def test_random_version_url(self, resources):
        random_version = resources["random_version"]
        random_version_url = resources["random_version_url"]

        completed_process = subprocess.run(
            args=[NAME, "--version-url", random_version],
            universal_newlines=True,
            stdout=subprocess.PIPE,
        )

        actual = str(completed_process.stdout.split()[0])
        expected = random_version_url

        assert actual == expected

    def test_latest_version_url(self, resources):
        latest_version_url = resources["latest_version_url"]

        completed_process = subprocess.run(
            args=[NAME, "--latest-url"],
            universal_newlines=True,
            stdout=subprocess.PIPE,
        )

        actual = str(completed_process.stdout.split()[0])
        expected = latest_version_url

        assert actual == expected

    def test_download_latest_version_no_extract(self, resources):
        latest_version = resources["latest_version"]
        filename_compressed = resources["filename_compressed"]

        get_driver = GetGeckoDriver()
        version = latest_version

        subprocess.run(args=[NAME, "--download-latest"], stdout=subprocess.PIPE)

        filepath = (
            f"{get_driver._output_path(version)}/geckodriver-v{version}-"
            f"{filename_compressed}"
        )

        actual = os.path.exists(filepath)
        expected = True

        assert actual == expected

    def test_download_latest_version_extract(self, resources):
        latest_version = resources["latest_version"]
        filename = resources["filename"]

        get_driver = GetGeckoDriver()

        subprocess.run(
            args=[NAME, "--download-latest", "--extract"],
            stdout=subprocess.PIPE,
        )

        filepath_extracted = f"{get_driver._output_path(latest_version)}/{filename}"

        actual = os.path.exists(filepath_extracted)
        expected = True

        assert actual == expected

    def test_download_latest_version_extract_custom_path(self, resources):
        filename = resources["filename"]

        get_driver = GetGeckoDriver()
        get_driver.download_latest_version(
            output_path="webdriver/bin/geckodriver",
            extract=True,
        )

        actual = os.path.exists("webdriver/bin/geckodriver/" + filename)
        expected = True

        assert actual == expected

    def test_download_random_version_no_extract(self, resources):
        random_version = resources["random_version"]
        filename_compressed = resources["filename_compressed"]

        get_driver = GetGeckoDriver()

        subprocess.run(
            args=[NAME, "--download-version", random_version],
            stdout=subprocess.PIPE,
        )

        filepath = (
            f"{get_driver._output_path(random_version)}/g"
            f"eckodriver-v{random_version}-{filename_compressed}"
        )

        actual = os.path.exists(filepath)
        expected = True

        assert actual == expected

    def test_download_random_version_extract(self, resources):
        random_version = resources["random_version"]
        filename = resources["filename"]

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

    def test_download_random_version_extract_custom_path(self, resources):
        random_version = resources["random_version"]
        filename = resources["filename"]

        get_driver = GetGeckoDriver()
        version = random_version
        get_driver.download_version(
            version,
            output_path="webdriver/bin/geckodriver",
            extract=True,
        )

        actual = os.path.exists(f"webdriver/bin/geckodriver/{filename}")
        expected = True

        assert actual == expected

    def test_install(self, resources):
        filename = resources["filename"]

        get_driver = GetGeckoDriver()
        output_path = get_driver.install()

        actual = os.path.isfile(f"{output_path}/{filename}")
        expected = True

        assert actual == expected

    def test_install_custom_path(self, resources):
        filename = resources["filename"]

        get_driver = GetGeckoDriver()
        output_path = get_driver.install("mydir1/mydir2")

        actual_bool = os.path.isfile(f"{output_path}/{filename}")
        expected_bool = True

        assert actual_bool == expected_bool

    def test_version(self):
        completed_process = subprocess.run(
            args=[NAME, "--version"],
            universal_newlines=True,
            stdout=subprocess.PIPE,
        )

        actual = completed_process.stdout.split()[0]
        expected = "v" + __version__

        assert actual == expected
