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

"""Script to list tools for Google Ads."""

import argparse

from google_ads_adk.discovery_converter import DiscoveryConverter
from google_ads_adk.toolset import GOOGLE_ADS_API_VERSION


def main() -> None:
    """Main function to list tools."""
    parser = argparse.ArgumentParser(description="List tools for Google Ads.")
    parser.parse_args()

    converter = DiscoveryConverter(
        f"https://googleads.googleapis.com/$discovery/rest?version={GOOGLE_ADS_API_VERSION}"
    )
    spec = converter.convert()
    op_ids = []
    for methods in spec.get("paths", {}).values():
        for operation in methods.values():
            op_id = operation.get("operationId")
            if op_id:
                op_ids.append(op_id)
    op_ids.sort()
    for op_id in op_ids:
        print(op_id)


if __name__ == "__main__":
    main()
