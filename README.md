**This is not an officially supported Google product.**

# Google Ads ADK Toolset

A specialized Agent Development Kit (ADK) Toolset that connects Large Language
Models to the Google Ads API.

This toolset dynamically generates precise OpenAPI JSON schemas by fetching the
Google Ads discovery document on-the-fly and mapping it onto the underlying REST
API using ADK's `OpenAPIToolset`. To prevent overwhelming LLMs with 170+
operations, you can easily isolate the **Core Primitives**—making it easy for AI
to query metrics, construct atomic mutations, and retrieve keyword ideas using
GAQL.

[![Continuous Integration](https://github.com/google-marketing-solutions/google-ads-adk/actions/workflows/ci.yml/badge.svg)](https://github.com/google-marketing-solutions/google-ads-adk/actions/workflows/ci.yml)
[![Code Style: Google](https://img.shields.io/badge/code%20style-google-4285F4.svg)](https://google.github.io/styleguide/pyguide.html)
[![Conventional Commits](https://img.shields.io/badge/conventional%20commits-1.0.0-fe5196.svg?logo=conventionalcommits)](https://conventionalcommits.org)
[![prek](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/j178/prek/master/docs/assets/badge-v0.json)](https://github.com/j178/prek)

## 🛠️ Typical Tools

Currently, it's recommended to filter the toolset to expose only critical
endpoints to prevent context exhaustion:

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

## ⚙️ Requirements

- Python 3.12+
- `uv` package manager
- Google Cloud OAuth2 Credentials (`client_id`, `client_secret`)
- Google Ads API Developer Token

## 🚀 Setup & Installation

1. **Install Dependencies:**

   ```bash
   uv sync
   ```

2. **Configure Environment Variables:** Copy `.env.example` to `.env`:

   ```env
   GOOGLE_ADS_CLIENT_ID="your-oauth2-client-id"
   GOOGLE_ADS_CLIENT_SECRET="your-oauth2-client-secret"
   GOOGLE_ADS_DEVELOPER_TOKEN="your-developer-token"
   GOOGLE_ADS_LOGIN_CUSTOMER_ID="1234567890" # Optional: For MCC Manager accounts
   ```

## 🧠 Using as a Skill

This repository is formatted as an ADK Skill. You can load it into your agent to
provide it with the necessary instructions on how to use the Google Ads API
effectively:

```python
from pathlib import Path
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset

# Load the skill from the cloned repository directory
google_ads_skill = load_skill_from_dir(Path("path/to/google-ads-adk"))

# Create a SkillToolset
my_skill_toolset = skill_toolset.SkillToolset(skills=[google_ads_skill])

# Start an ADK agent with both the tools and the skill
agent = Agent(model="gemini-2.5-pro", tools=[toolset, my_skill_toolset])
```

## 🔌 Using with ADK

When you add this toolset to your ADK Agent, it will automatically prompt the
user by way of an OAuth 2.0 browser popup to log in and securely obtain and
store credentials using ADK's native interactive OIDC flow!

```python
import os
from google.adk.agents import Agent
from google_ads_adk import GoogleAdsToolset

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
agent = Agent(model="gemini-2.5-pro", tools=[toolset])

if __name__ == "__main__":
    from google.adk.runners import cli_runner

    cli_runner.run(agent)
```

## 🏗️ Exposing Additional Endpoints

The project uses the live discovery document at
`https://googleads.googleapis.com/$discovery/rest?version=v23` to auto-generate
the tool schemas.

To expose additional endpoints, simply add the `operationId` (as defined in the
Google Ads Discovery document) to your `tool_filter` list when instantiating the
`GoogleAdsToolset`.

## 🎮 Running the ADK Example Agent

This repository includes a ready-to-run example ADK agent in the `example/`
directory. It comes pre-configured with the Google Ads Toolset and the necessary
skill instructions.

To start interacting with the example agent, run:

```bash
uv run adk web example
```
