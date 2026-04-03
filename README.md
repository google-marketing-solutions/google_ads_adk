**This is not an officially supported Google product.**

# Google Ads ADK Toolset

**Google Ads ADK Toolset** enables Large Language Models (LLMs) to interact
seamlessly with the Google Ads API.

It dynamically generates precise OpenAPI schemas from the live Google Ads
Discovery document, allowing your AI agents to query metrics, manage campaigns,
and generate keyword ideas using natural language.

⚡ **Key Features:**

- **Dynamic Schema Generation**: Always up-to-date with the latest Google Ads
  API version by fetching the discovery document on-the-fly.
- **Smart Filtering**: Prevents LLM context exhaustion by exposing only the
  essential "Core Primitives" out of 170+ available operations.
- **Automatic OAuth2**: Handles complex authentication flows out-of-the-box by
  way of ADK's native interactive OIDC flow.

[![Continuous Integration](https://github.com/google-marketing-solutions/google-ads-adk/actions/workflows/ci.yml/badge.svg)](https://github.com/google-marketing-solutions/google-ads-adk/actions/workflows/ci.yml)
[![Code Style: Google](https://img.shields.io/badge/code%20style-google-4285F4.svg)](https://google.github.io/styleguide/pyguide.html)
[![Conventional Commits](https://img.shields.io/badge/conventional%20commits-1.0.0-fe5196.svg?logo=conventionalcommits)](https://conventionalcommits.org)
[![prek](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/j178/prek/master/docs/assets/badge-v0.json)](https://github.com/j178/prek)

## 🚀 Quick Start

### ⚙️ Requirements

- Python 3.12+
- `uv` package manager
- Google Cloud OAuth2 Credentials (`client_id`, `client_secret`)
- Google Ads API Developer Token

### 📦 Installation

1. **Install Dependencies:**

   ```bash
   uv sync --all-extras
   ```

2. **Configure Environment Variables:** Copy `.env.example` to `.env` and fill
   in your credentials:

   ```env
   GOOGLE_ADS_CLIENT_ID="your-oauth2-client-id"
   GOOGLE_ADS_CLIENT_SECRET="your-oauth2-client-secret"
   GOOGLE_ADS_DEVELOPER_TOKEN="your-developer-token"
   GOOGLE_ADS_LOGIN_CUSTOMER_ID="1234567890" # Optional: For MCC Manager accounts
   ```

## 🔌 Usage

This repository can be used as a standalone ADK Toolset or loaded as a Skill.

### 1. Using with ADK (Standalone Toolset)

When you add this toolset to your ADK Agent, it will automatically prompt the
user by way of an OAuth 2.0 browser popup to log in and securely obtain
credentials.

```python
import os
from google.adk.agents import Agent
from google_ads_adk import GoogleAdsToolset

# Define the core operations you want to expose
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

# Start an ADK agent with the tools
agent = Agent(model="gemini-3.1-flash-lite-preview", tools=[toolset])

if __name__ == "__main__":
    from google.adk.runners import cli_runner

    cli_runner.run(agent)
```

### 2. Loading as a Skill

You can also load this repository as an ADK Skill to provide your agent with
high-level instructions on how to use the tools effectively.

```python
from pathlib import Path
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset

# Load the skill from the repository directory
google_ads_skill = load_skill_from_dir(Path("path/to/google-ads-adk"))

# Create a SkillToolset
my_skill_toolset = skill_toolset.SkillToolset(skills=[google_ads_skill])

# Start an ADK agent with both the tools and the skill
# (Assumes 'toolset' is initialized as shown in the previous section)
agent = Agent(
    model="gemini-3.1-flash-lite-preview", tools=[toolset, my_skill_toolset]
)
```

## 🛠️ Customizing & Exploring Tools

### Core Primitives (Recommended)

By default, we recommend filtering the toolset to expose only critical endpoints
to prevent LLM context exhaustion:

- `googleads_customers_google_ads_search`: Read campaigns, metrics, ad groups,
  and reports using GAQL.
- `googleads_customers_google_ads_mutate`: Execute atomic, cross-resource
  create/update/remove operations.
- `googleads_google_ads_fields_search`: Query the live API schema dynamically to
  discover valid fields/GAQL logic.
- `googleads_customers_generate_keyword_ideas`: Generate lists of keyword ideas
  from a website URL or seed texts.
- `googleads_keyword_theme_constants_suggest`: Match natural language texts to
  precise keyword themes.
- `googleads_customers_search_audience_insights_attributes`: Discover audience
  insights dynamically.
- `googleads_customers_recommendations_apply`: Apply Google-generated
  optimization recommendations.

### Exposing Additional Endpoints

To expose additional endpoints, simply add the `operationId` (as defined in the
Google Ads Discovery document) to your `tool_filter` list when instantiating the
`GoogleAdsToolset`.

### Exploring Available Tools

You can list all available tools for the Google Ads API using the `list-tools`
utility command.

```shell
uv run list-tools
```

## 🎮 Running the ADK Example Agent

This repository includes a ready-to-run example ADK agent in the `example/`
directory.

To start interacting with the example agent, run:

```bash
uv run adk web
```

Then, select the example agent in the ADK web UI.
