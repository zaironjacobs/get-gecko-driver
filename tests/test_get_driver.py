from unittest import mock

import pytest
import requests

from get_gecko_driver import GetGeckoDriver
from get_gecko_driver import constants
from get_gecko_driver.exceptions import GetGeckoDriverError


class TestGetDriver:
    @pytest.mark.parametrize(
        "request_exception",
        [
            requests.exceptions.ConnectTimeout("connection timed out"),
            requests.exceptions.ConnectionError("connection failed"),
        ],
    )
    def test_latest_version_request_exception(self, request_exception):
        get_driver = GetGeckoDriver()

        with mock.patch(
            "get_gecko_driver.get_driver.requests.get",
            side_effect=request_exception,
        ) as mock_get:
            with pytest.raises(GetGeckoDriverError) as exc_info:
                get_driver.latest_version()

        assert exc_info.value.__cause__ is request_exception
        mock_get.assert_called_once_with(
            constants.GECKODRIVER_RELEASES_URL, timeout=30
        )

    @pytest.mark.parametrize(
        "request_exception",
        [
            requests.exceptions.ConnectTimeout("connection timed out"),
            requests.exceptions.ConnectionError("connection failed"),
        ],
    )
    def test_get_all_geckodriver_versions_request_exception(
        self, request_exception
    ):
        get_driver = GetGeckoDriver()

        with mock.patch(
            "get_gecko_driver.get_driver.requests.get",
            side_effect=request_exception,
        ) as mock_get:
            with pytest.raises(GetGeckoDriverError) as exc_info:
                # Name-mangled private method.
                get_driver._GetGeckoDriver__get_all_geckodriver_versions()

        assert exc_info.value.__cause__ is request_exception
        mock_get.assert_called_once_with(
            constants.GITHUB_GECKODRIVER_TAGS_URL, timeout=30
        )
