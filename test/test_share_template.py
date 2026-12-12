import requests

import gradio as gr


def test_share_mode_falls_back_to_local_frontend_when_share_html_missing():
    with gr.Blocks(analytics_enabled=False) as demo:
        gr.Textbox()
    _, url, _ = demo.launch(prevent_thread_lock=True, quiet=True)
    try:
        # Simulate share mode without creating a real tunnel.
        demo.share = True
        r = requests.get(url, timeout=10)
        assert r.status_code == 200
        assert "assets/" in r.text
    finally:
        demo.close()
