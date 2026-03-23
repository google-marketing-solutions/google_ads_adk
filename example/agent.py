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

"""Example agent using the Google Ads ADK Toolset."""

import os
from pathlib import Path

from google.adk.agents.llm_agent import Agent
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset

from google_ads_adk import GoogleAdsToolset

# Load the Google Ads ADK Skill from the repository root
# This provides the LLM with critical instructions on how to use the API
google_ads_skill = load_skill_from_dir(Path(__file__).parent.parent)
my_skill_toolset = skill_toolset.SkillToolset(skills=[google_ads_skill])

# Instantiate the Google Ads Toolset
# Using a filtered subset of tools to prevent exceeding LLM context limits.
CORE_PRIMITIVES = [
    "googleads_customers_google_ads_search",
    "googleads_customers_google_ads_mutate",
    "googleads_google_ads_fields_search",
    "googleads_customers_generate_keyword_ideas",
    "googleads_keyword_theme_constants_suggest",
    "googleads_customers_search_audience_insights_attributes",
    "googleads_customers_recommendations_apply",
]

toolset = GoogleAdsToolset(
    developer_token=os.environ["GOOGLE_ADS_DEVELOPER_TOKEN"],
    client_id=os.environ["GOOGLE_ADS_CLIENT_ID"],
    client_secret=os.environ["GOOGLE_ADS_CLIENT_SECRET"],
    login_customer_id=os.environ.get("GOOGLE_ADS_LOGIN_CUSTOMER_ID"),
    tool_filter=CORE_PRIMITIVES,
)

root_agent = Agent(
    model="gemini-3.1-flash-lite-preview",
    name="root_agent",
    description="A helpful assistant for user questions about Google Ads.",
    instruction="""Answer user questions to the best of your knowledge using the Google Ads API tools.

IMPORTANT: You must use the exact tool names provided in your tool definitions, which are in snake_case format (e.g., use 'googleads_customers_google_ads_search', NOT 'googleAdsSearch').""",
    tools=[toolset, my_skill_toolset],
)
