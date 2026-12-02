# FoxAPIs source

This is a declarative (manifest-only) connector. It reads Form D raises, layoff records and executive changes from the [FoxAPIs REST API](https://foxapis.com/docs). For the YAML format, see the [Low-Code CDK Overview](https://docs.airbyte.com/connector-development/config-based/low-code-cdk-overview).

For user-facing documentation and setup guides, see the connector's page on [docs.airbyte.com](https://docs.airbyte.com/integrations/sources/foxapis).

## Development

For local development and testing, see [Developing Connectors Locally](https://docs.airbyte.com/connector-development/local-connector-development).

The streams read through windows of at most 90 days because the API limits one search to 93 days. Each record the API returns is charged in credits from the account of the key, so test with a recent `start_date`. A key with free starting credits: https://foxapis.com/trial . The public demo key printed in the FoxAPIs docs works for a few calls a day.
