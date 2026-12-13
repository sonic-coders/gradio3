import re

import pytest
import requests

import gradio as gr


@pytest.fixture(scope="module")
def app_url():
    with gr.Blocks(analytics_enabled=False) as demo:
        gr.Textbox()
    _, url, _ = demo.launch(prevent_thread_lock=True, quiet=True)
    yield url
    demo.close()


def _entry_js(url):
    html = requests.get(url, timeout=10).text
    return re.findall(r'src="\./(assets/[^"]+\.js)"', html)[0]


def test_assets_are_gzipped_and_cacheable(app_url):
    path = _entry_js(app_url)
    plain = requests.get(
        app_url + path, headers={"Accept-Encoding": "identity"}, timeout=10
    )
    assert plain.status_code == 200
    assert "content-encoding" not in plain.headers

    r = requests.get(app_url + path, headers={"Accept-Encoding": "gzip"}, timeout=10)
    assert r.status_code == 200
    assert r.headers["content-encoding"] == "gzip"
    assert int(r.headers["content-length"]) < len(plain.content)
    assert "immutable" in r.headers["cache-control"]
    assert r.content == plain.content  # requests transparently decodes gzip


def test_conditional_request_returns_304(app_url):
    path = _entry_js(app_url)
    h = {"Accept-Encoding": "gzip"}
    etag = requests.get(app_url + path, headers=h, timeout=10).headers["etag"]
    r = requests.get(
        app_url + path, headers={**h, "If-None-Match": etag}, timeout=10
    )
    assert r.status_code == 304


def test_range_requests_are_not_compressed(app_url):
    path = _entry_js(app_url)
    r = requests.get(
        app_url + path,
        headers={"Range": "bytes=0-9", "Accept-Encoding": "gzip"},
        timeout=10,
    )
    assert r.status_code == 206
    assert len(r.content) == 10


def test_missing_asset_is_404(app_url):
    assert requests.get(app_url + "assets/nope.js", timeout=10).status_code == 404
