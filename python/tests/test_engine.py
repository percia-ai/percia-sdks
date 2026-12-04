from __future__ import annotations

import json

import pytest

from percia import EngineInfo, ValidationError, engine_of

from .mock_server import Fail, Json

BASE = {"sourceUrl": "percia-file://upl_1", "goal": "A person is standing at the front door"}
TESTER_WATCH = {
    "id": "w_1",
    "engine": "preview-211",
    "engineRunning": {"engine": "preview-211", "release": "v2-0.12.0"},
}


def sent(server):  # type: ignore[no-untyped-def]
    return json.loads(server.requests[-1].content)


def test_create_without_engine_sends_no_engine_field(client, server):  # type: ignore[no-untyped-def]
    client.watches.create(BASE)
    assert "engine" not in sent(server)


def test_create_with_engine_keyword_passes_it_in_the_body(client, server):  # type: ignore[no-untyped-def]
    client.watches.create(BASE, engine="preview-211")
    body = sent(server)
    assert body["engine"] == "preview-211"
    assert body["goal"] == BASE["goal"] and body["sourceUrl"] == BASE["sourceUrl"]
    assert server.requests[-1].url.path == "/api/watches/owned"


def test_engine_key_in_a_plain_dict_also_passes_through(client, server):  # type: ignore[no-untyped-def]
    client.watches.create({**BASE, "engine": "standard"})
    assert sent(server)["engine"] == "standard"


def test_engine_keyword_works_with_a_generated_body_model(client, server):  # type: ignore[no-untyped-def]
    from percia._generated.models.create_watch_body import CreateWatchBody

    model = CreateWatchBody.from_dict(dict(BASE))
    client.watches.create(model, engine="preview-211")
    assert sent(server)["engine"] == "preview-211"
    assert "engine" not in model.to_dict()  # the caller's model is not changed


def test_engine_refused_for_an_account_without_access(client, server):  # type: ignore[no-untyped-def]
    server.script("POST", "/watches/owned", [Fail(400, code="invalid_request")])
    with pytest.raises(ValidationError):
        client.watches.create(BASE, engine="preview-211")


def test_engine_of_reads_the_engine_back_from_a_created_watch(client, server):  # type: ignore[no-untyped-def]
    server.script(
        "POST", "/watches/owned", [Json({**TESTER_WATCH, "sourceUrl": BASE["sourceUrl"], "goal": BASE["goal"]}, 201)]
    )
    w = client.watches.create(BASE, engine="preview-211")
    assert engine_of(w) == EngineInfo(line="preview-211", running="preview-211", release="v2-0.12.0")


def test_engine_of_dict_and_none():
    assert engine_of(TESTER_WATCH) == EngineInfo("preview-211", "preview-211", "v2-0.12.0")
    assert engine_of({"id": "w_2"}) is None
    assert engine_of({"engine": "standard", "engineRunning": {"engine": None, "release": None}}) == EngineInfo(
        "standard", None, None
    )


@pytest.mark.asyncio
async def test_async_create_with_engine(aclient, server):  # type: ignore[no-untyped-def]
    await aclient.watches.create(BASE, engine="preview-211")
    assert sent(server)["engine"] == "preview-211"
