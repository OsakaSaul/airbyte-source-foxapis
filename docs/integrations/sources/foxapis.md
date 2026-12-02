# FoxAPIs

<HideInUI>

This page contains the setup guide and reference information for the [FoxAPIs](https://foxapis.com) source connector.

</HideInUI>

## Overview

The FoxAPIs source reads sourced records about US companies from the [FoxAPIs REST API](https://foxapis.com/docs): private raises filed on Form D, layoff records, and executive appointments and departures reported in company filings. Every record carries a link to its source.

## Prerequisites

- A FoxAPIs API key. Create one at [foxapis.com/trial](https://foxapis.com/trial); new accounts get free starting credits.
- Credits. Each record the API returns is charged from the account of the key, and a request that returns nothing is not charged. The price of each call is on the [FoxAPIs pricing page](https://foxapis.com/pricing).

## Setup guide

1. Add a new FoxAPIs source.
2. For **API key**, paste your FoxAPIs key.
3. For **Start date**, enter the earliest filing or notice date to read, in `YYYY-MM-DD` format. Start with a recent date, because every record returned is charged.
4. Optional: set **State**, **Industry** or **Company** to read only matching records.
5. Test and save the source.

## Supported sync modes

| Feature | Supported |
| :--- | :--- |
| Full Refresh Sync | Yes |
| Incremental Sync | Yes |
| Replicate Incremental Deletes | No |
| Replicate Incremental Updates | No |

## Supported streams

| Stream | Primary key | Cursor | Description |
| :--- | :--- | :--- | :--- |
| `form_d_raises` | `accession` | `filed` | Private raises filed on Form D, newest first, with the amounts sold and offered and a link to the filing. |
| `layoffs` | `source_url`, `company`, `date`, `city` | `date` | US layoff records with company, place, number of affected employees and a link to the notice. |
| `executive_changes` | `accession` | `filed` | One record per filing that reports an executive appointment or departure, with the people and roles named in it and links to the filing. |

## Filters

**State** and **Industry** apply to `form_d_raises`. **State** and **Company** apply to `layoffs`. **Company** applies to `executive_changes`. A filter that is empty is not sent.

## Limitations

- The API limits one search to 93 days, so the connector reads in windows of 90 days from the start date to today.
- The records are for research. Do not use them to decide on credit, employment, housing or insurance eligibility.

## Rate limits

The public demo key printed in the FoxAPIs documentation allows 20 direct calls a day from one address, which is enough to test the connection but not to sync.

## IP allow list

If you use Airbyte Cloud and your organization restricts access to specific IPs, add the [Airbyte Cloud IP addresses](https://docs.airbyte.com/platform/operating-airbyte/ip-allowlist) to your allow list.

## Changelog

<details>
  <summary>Expand to review</summary>

| Version | Date       | Pull Request | Subject       |
| :------ | :--------- | :----------- | :------------ |
| 0.1.0   | 2026-12-02 |              | Initial release |

</details>
