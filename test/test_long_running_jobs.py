import time

import pytest

import gradio as gr
from gradio_client import Client


@pytest.fixture(scope="module")
def slow_app():
    def slow(name, progress=gr.Progress()):
        # Longer than httpx's default 5s timeout, which used to surface as an
        # empty "Error" in the UI after the progress bar had already started.
        for _ in progress.tqdm(range(6)):
            time.sleep(1)
        return f"done {name}"

    with gr.Blocks(analytics_enabled=False) as demo:
        inp = gr.Textbox()
        out = gr.Textbox()
        inp.submit(slow, inp, out, api_name="slow")
    demo.queue()
    _, url, _ = demo.launch(prevent_thread_lock=True, quiet=True)
    yield url
    demo.close()


def test_job_longer_than_five_seconds_succeeds(slow_app):
    assert Client(slow_app, verbose=False).predict("x", api_name="/slow") == "done x"
