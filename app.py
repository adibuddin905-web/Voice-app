import os
import tempfile

import gradio as gr
import torch
from TTS.api import TTS

os.environ["COQUI_TOS_AGREED"] = "1"  # XTTS license (non-commercial) accept
device = "cuda" if torch.cuda.is_available() else "cpu"
print("Model load ho raha hai (pehli baar ~2GB download hoga)...")
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)

LANGS = {"Hindi": "hi", "English": "en"}


def speak(text, lang, emotion, normal, happy, sad, angry, speed, temperature):
    samples = {"Normal": normal, "Happy": happy, "Sad": sad, "Angry": angry}
    ref = samples.get(emotion) or normal
    if not ref:
        raise gr.Error("Pehle apni 'Normal' awaaz ka sample record/upload karo.")
    if not text.strip():
        raise gr.Error("Kuch text likho.")
    out = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    tts.tts_to_file(
        text=text,
        speaker_wav=ref,
        language=LANGS[lang],
        file_path=out,
        speed=speed,
        temperature=temperature,
    )
    return out


with gr.Blocks(title="Meri Awaaz Clone") as demo:
    gr.Markdown(
        "# 🎙️ Meri Awaaz Clone\n"
        "**Step 1:** Apni awaaz ke samples daalo (10-30 sec, saaf awaaz, no noise).\n\n"
        "**Step 2:** Text likho, emotion chuno, audio banao.\n\n"
        "⚠️ Sirf apni hi awaaz clone karo, kisi aur ki permission ke bina nahi."
    )
    with gr.Row():
        normal = gr.Audio(label="Normal awaaz (zaroori)", sources=["microphone", "upload"], type="filepath")
        happy = gr.Audio(label="Khush awaaz (optional)", sources=["microphone", "upload"], type="filepath")
    with gr.Row():
        sad = gr.Audio(label="Udaas awaaz (optional)", sources=["microphone", "upload"], type="filepath")
        angry = gr.Audio(label="Gussa awaaz (optional)", sources=["microphone", "upload"], type="filepath")

    text = gr.Textbox(label="Text likho", lines=5, placeholder="Yahan kuch bhi likho...")
    with gr.Row():
        lang = gr.Radio(list(LANGS), value="Hindi", label="Bhasha")
        emotion = gr.Radio(["Normal", "Happy", "Sad", "Angry"], value="Normal", label="Expression")
    with gr.Row():
        speed = gr.Slider(0.7, 1.3, value=1.0, step=0.05, label="Speed")
        temperature = gr.Slider(0.3, 1.0, value=0.7, step=0.05, label="Expressiveness (zyada = zyada utaar-chadhav)")

    btn = gr.Button("🔊 Meri awaaz me bolo", variant="primary")
    audio_out = gr.Audio(label="Result", type="filepath")
    btn.click(speak, [text, lang, emotion, normal, happy, sad, angry, speed, temperature], audio_out)

demo.launch(share=bool(os.environ.get("SHARE")))
