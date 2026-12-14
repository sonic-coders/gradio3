import pytest

import gradio as gr


def identity(x):
    return x


class TestEventComponentValidation:
    def test_non_component_in_inputs_list(self):
        with gr.Blocks():
            box = gr.Textbox()
            btn = gr.Button()
            with pytest.raises(TypeError, match=r"`inputs`.*position 1.*int"):
                btn.click(identity, [box, 0], box)

    def test_non_component_in_outputs_list(self):
        with gr.Blocks():
            box = gr.Textbox()
            btn = gr.Button()
            with pytest.raises(TypeError, match=r"`outputs`.*position 1.*int"):
                btn.click(identity, box, [box, 1])

    def test_non_component_as_single_input(self):
        with gr.Blocks():
            box = gr.Textbox()
            btn = gr.Button()
            with pytest.raises(TypeError, match="`inputs`"):
                btn.click(identity, 5, box)

    def test_non_component_in_set(self):
        with gr.Blocks():
            box = gr.Textbox()
            btn = gr.Button()
            with pytest.raises(TypeError, match="`inputs`"):
                btn.click(lambda d: d[box], {box, 2}, box)

    def test_load_event(self):
        with gr.Blocks() as demo:
            box = gr.Textbox()
            with pytest.raises(TypeError, match="`load\\(\\)`"):
                demo.load(identity, [box, 0], box)

    def test_invalid_cancels(self):
        with gr.Blocks():
            box = gr.Textbox()
            btn = gr.Button()
            with pytest.raises(ValueError, match="cancels"):
                btn.click(identity, box, box, cancels=[1])

    def test_valid_events_still_work(self):
        with gr.Blocks() as demo:
            box = gr.Textbox()
            btn = gr.Button()
            btn.click(identity, box, box)
            btn.click(identity, {box}, box)
        assert len(demo.dependencies) == 2
