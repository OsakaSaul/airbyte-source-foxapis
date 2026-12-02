"""Offline check of source-foxapis manifest.yaml with the Airbyte CDK (HTTP answers replaced)."""
import json
import logging
import sys

import responses
import yaml
from airbyte_cdk.models import ConfiguredAirbyteCatalog, ConfiguredAirbyteStream, DestinationSyncMode, SyncMode
from airbyte_cdk import YamlDeclarativeSource

manifest = yaml.safe_load(open("airbyte-integrations/connectors/source-foxapis/manifest.yaml", encoding="utf-8"))
config = {"api_key": "fxp_live_DEMO00000000000000000000000", "start_date": "2026-11-20", "state": "CA"}
log = logging.getLogger("t")
PATH = "airbyte-integrations/connectors/source-foxapis/manifest.yaml"
source = YamlDeclarativeSource(path_to_yaml=PATH, config=config)

spec = source.spec(log)
assert spec.connectionSpecification["required"] == ["api_key", "start_date"], spec
print("spec ok; secret:", spec.connectionSpecification["properties"]["api_key"]["airbyte_secret"])

catalog = source.discover(log, config)
names = sorted(s.name for s in catalog.streams)
assert names == ["executive_changes", "form_d_raises", "layoffs"], names
for s in catalog.streams:
    assert SyncMode.incremental in s.supported_sync_modes, s.name
    assert s.source_defined_primary_key, s.name
print("discover ok:", names)

ROW = {"accession": "0002167917-26-000001", "filed": "2026-12-01", "issuer": "Example Fund LLC", "source_url": "https://example.com/f"}
LAY = {"date": "2026-12-01", "company": "Example RV", "city": "Goshen, IN", "state": "OR", "employees": 3, "source_url": "https://example.com/n"}
EXE = {"accession": "0001065696-26-000047", "filed": "2026-10-23", "company": "EXAMPLE CORP", "changes": [{"role": "CEO", "person": "Jane Example", "change_type": "departed"}]}


def read(stream_name, mocks):
    cat = ConfiguredAirbyteCatalog(
        streams=[
            ConfiguredAirbyteStream(
                stream=next(s for s in catalog.streams if s.name == stream_name),
                sync_mode=SyncMode.incremental,
                destination_sync_mode=DestinationSyncMode.append,
            )
        ]
    )
    with responses.RequestsMock(assert_all_requests_are_fired=False) as rsps:
        for m in mocks:
            rsps.add(*m[0], **m[1])
        src = YamlDeclarativeSource(path_to_yaml=PATH, catalog=cat, config=config, state=[])
        msgs = list(src.read(log, config, cat, []))
        return msgs, list(rsps.calls)


GET, POST = responses.GET, responses.POST
# form d: two pages through the cursor; one 90-day window needs only one slice list per window
msgs, calls = read(
    "form_d_raises",
    [
        ((GET, "https://api.foxapis.com/v1/raises/form-d/list"), {"json": {"rows": [ROW], "has_more": True, "next_cursor": "abc"}, "match": [responses.matchers.query_param_matcher({"state": "CA", "date_from": "2026-11-20", "date_to": "2026-12-02", "limit": "100"}, strict_match=False)]}),
        ((GET, "https://api.foxapis.com/v1/raises/form-d/list"), {"json": {"rows": [{**ROW, "accession": "0002167917-26-000002"}], "has_more": False, "next_cursor": None}, "match": [responses.matchers.query_param_matcher({"cursor": "abc"}, strict_match=False)]}),
    ],
)
recs = [m.record.data for m in msgs if m.record]
assert [r["accession"] for r in recs] == ["0002167917-26-000001", "0002167917-26-000002"], recs
first = calls[0].request
assert first.headers["Authorization"] == "Bearer " + config["api_key"]
print("form_d ok: 2 records over 2 pages; url:", first.url)

msgs, calls = read(
    "layoffs",
    [((GET, "https://api.foxapis.com/v1/layoffs/list"), {"json": {"rows": [LAY], "has_more": False, "next_cursor": None}})],
)
recs = [m.record.data for m in msgs if m.record]
assert recs and recs[0]["company"] == "Example RV"
print("layoffs ok; url:", calls[0].request.url)
assert "company=" not in calls[0].request.url or "company=&" not in calls[0].request.url + "&", "empty company sent"

msgs, calls = read(
    "executive_changes",
    [((POST, "https://api.foxapis.com/v1/executive_changes"), {"json": {"records": [EXE], "page": 1, "page_size": 10}})],
)
recs = [m.record.data for m in msgs if m.record]
assert recs and recs[0]["changes"][0]["person"] == "Jane Example"
body = json.loads(calls[0].request.body)
print("executive_changes ok; body:", body)
state = [m.state for m in msgs if m.state]
print("state messages:", len(state))
