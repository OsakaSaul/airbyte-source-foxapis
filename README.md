# source-foxapis for Airbyte

A low-code (declarative manifest) Airbyte source for FoxAPIs: SEC Form D private raises, US state WARN layoff notices and executive changes from 8-K filings. Streams: `form_d_raises`, `layoffs`, `executive_changes`, incremental by filing or notice date. Auth: one bearer API key (`api_key`); a key with starting credits is at https://foxapis.com/trial?ref=gh-airbyte. Calls are charged in credits from the account of the key.

Layout follows the airbytehq/airbyte repository so the folder can be copied in as it is:

- `airbyte-integrations/connectors/source-foxapis/` : `manifest.yaml`, `metadata.yaml`, `acceptance-test-config.yml`, `icon.svg`, `README.md`, `integration_tests/`
- `docs/integrations/sources/foxapis.md` : the connector documentation page
- `check_manifest.py` : reads every stream through the Airbyte CDK against mocked answers (needs `pip install airbyte-cdk responses pyyaml`); only the public demo key appears in the files

Status: not yet submitted to Airbyte. The Airbyte acceptance tests (`airbyte-ci connectors test`) have not been run. MIT licence.

---

Part of the Fox family, made by one developer: [FoxAPIs](https://foxapis.com), [FoxPlug](https://foxplug.com), [GetFoxChat](https://getfoxchat.com) and [MentionFox](https://mentionfox.com). Every product is listed at https://github.com/OsakaSaul/OsakaSaul .
