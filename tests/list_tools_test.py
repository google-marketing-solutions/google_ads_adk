# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tests for list_tools.py."""

import runpy
import sys
from unittest.mock import MagicMock
from unittest.mock import patch

import pytest

from google_ads_adk.utils.list_tools import main


@patch("google_ads_adk.utils.list_tools.DiscoveryConverter")
def test_main(
    mock_converter_class: MagicMock, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test main function."""
    mock_converter = MagicMock()
    mock_converter_class.return_value = mock_converter
    mock_converter.convert.return_value = {
        "paths": {
            "/path1": {"get": {"operationId": "apple"}},
            "/path2": {"post": {"operationId": "banana"}},
        }
    }

    with patch.object(sys, "argv", ["list-tools"]):
        main()

    captured = capsys.readouterr()
    assert "apple" in captured.out
    assert "banana" in captured.out


def test_main_execution():
    """Test main execution using runpy."""
    with patch(
        "google_ads_adk.utils.list_tools.DiscoveryConverter"
    ) as mock_converter_class:
        mock_converter = MagicMock()
        mock_converter_class.return_value = mock_converter
        mock_converter.convert.return_value = {
            "paths": {
                "/path1": {"get": {"operationId": "apple"}},
            }
        }
        with patch.object(sys, "argv", ["list-tools"]):
            runpy.run_module(
                "google_ads_adk.utils.list_tools", run_name="__main__"
            )
