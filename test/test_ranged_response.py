import pytest

import gradio as gr
from gradio.ranged_response import ClosedRange, OpenRange


class TestOpenRangeClamp:
    def test_open_ended_range_is_inclusive(self):
        assert OpenRange(0).clamp(0, 99) == ClosedRange(0, 99)
        assert len(OpenRange(0).clamp(0, 99)) == 100

    def test_end_beyond_file_is_clamped(self):
        assert OpenRange(10, 99999).clamp(0, 99) == ClosedRange(10, 99)

    def test_single_byte_range(self):
        assert len(OpenRange(0, 0).clamp(0, 99)) == 1


@pytest.fixture
def served_file(tmp_path):
    path = tmp_path / "data.txt"
    path.write_bytes(b"0123456789" * 10)
    with gr.Blocks(analytics_enabled=False) as demo:
        pass
    demo.allowed_paths = [str(tmp_path)]
    _, local_url, _ = demo.launch(prevent_thread_lock=True, quiet=True)
    yield local_url.rstrip("/"), path
    demo.close()


@pytest.mark.parametrize(
    "header,status,length",
    [
        ("bytes=0-9", 206, 10),
        ("bytes=0-", 206, 100),
        ("bytes=5-", 206, 95),
        ("bytes=0-99999", 206, 100),
        ("bytes=-5", 206, 5),
        ("bytes=0-9,20-29", 206, None),  # multipart, handled by Starlette
        ("bytes=1000-", 416, None),
    ],
)
def test_file_route_range_requests(served_file, header, status, length):
    import requests

    url, path = served_file
    r = requests.get(f"{url}/file={path}", headers={"Range": header}, timeout=5)
    assert r.status_code == status
    if length is not None:
        assert len(r.content) == length
