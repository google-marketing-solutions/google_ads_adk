---
name: google-ads-adk
description: Connects agents to the Google Ads API. Use this skill when you need to query Google Ads metrics, execute mutations (create/update/remove campaigns, ad groups, etc.), retrieve keyword ideas, or interact with Google Ads accounts.
license: Apache-2.0
---

# Google Ads ADK Skill

This skill provides capabilities to interact with the Google Ads API using the
`google-ads-adk` toolset. It allows you to query metrics, manage campaigns, and
retrieve insights using Google Ads Query Language (GAQL) and the REST API
operations.

## Core Capabilities

When this skill is loaded, you have access to core Google Ads API primitives.
You should use these primitives to fulfill user requests related to Google Ads:

1. **Querying Data (`googleads_customers_google_ads_search`)**: Use this tool to
   read campaigns, metrics, ad groups, and reports using GAQL (Google Ads Query
   Language). *Example:*
   `SELECT campaign.id, campaign.name, metrics.impressions, metrics.clicks FROM campaign WHERE segments.date DURING LAST_7_DAYS`

2. **Executing Mutations (`googleads_customers_google_ads_mutate`)**: Use this
   tool to execute atomic, cross-resource create/update/remove operations.

3. **Discovering Schema (`googleads_google_ads_fields_search`)**: Use this tool
   to query the live API schema dynamically to discover valid fields, resources,
   and GAQL logic. If you are unsure which fields can be selected or filtered in
   a GAQL query, use this tool first.

4. **Keyword Ideas (`googleads_customers_generate_keyword_ideas`)**: Generate
   lists of keyword ideas from a website URL or seed texts to help users with
   keyword planning.

5. **Keyword Themes (`googleads_keyword_theme_constants_suggest`)**: Match
   natural language texts to precise keyword themes.

6. **Audience Insights
   (`googleads_customers_search_audience_insights_attributes`)**: Discover
   audience insights dynamically.

7. **Recommendations (`googleads_customers_recommendations_apply`)**: Apply
   Google-generated optimization recommendations to accounts.

## Best Practices for Agents

- **Always verify fields**: If you are generating a GAQL query and are not 100%
  sure if a field exists or is compatible with other fields, use the
  `googleads_google_ads_fields_search` tool to look it up.
- **Use customer IDs correctly**: Most tools require a `customerId`. Ensure you
  obtain the correct 10-digit customer ID (without dashes) from the user or
  context before making API calls.
- **Understand the schema**: The Google Ads API relies heavily on specific JSON
  structures for mutations. If you receive schema validation errors, carefully
  inspect the OpenAPI specification or use the schema discovery tool to correct
  your payload.
