#!/usr/bin/env python3
"""Dem-Bilge-9B-Instruct-TR için tarayıcıda çalışan basit sohbet arayüzü.

    pip install gradio
    python app.py                 # http://127.0.0.1:7860
    python app.py --share         # geçici genel bağlantı
"""

import argparse
import inspect
from pathlib import Path
from threading import Thread

import gradio as gr
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer

parser = argparse.ArgumentParser()
parser.add_argument("--model", default=str(Path(__file__).resolve().parent), help="model klasörü")
parser.add_argument("--share", action="store_true")
args = parser.parse_args()

device = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float32 if device == "cpu" else torch.bfloat16

tokenizer = AutoTokenizer.from_pretrained(args.model)
model = AutoModelForCausalLM.from_pretrained(args.model, dtype=dtype, device_map=device).eval()


def text_of(content) -> str:
    """Gradio sürümüne göre mesaj içeriği düz metin ya da parça listesi olabilir."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(p.get("text", "") if isinstance(p, dict) else str(p) for p in content)
    if isinstance(content, dict):
        return content.get("text", "")
    return str(content or "")


def chat(message, history, system: str, temperature: float, max_tokens: float):
    messages = [{"role": "system", "content": system}] if system.strip() else []
    for turn in history:
        if turn.get("role") in ("user", "assistant"):
            messages.append({"role": turn["role"], "content": text_of(turn.get("content"))})
    messages.append({"role": "user", "content": text_of(message)})

    inputs = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors="pt", return_dict=True
    ).to(model.device)
    streamer = TextIteratorStreamer(tokenizer, skip_prompt=True, skip_special_tokens=True)
    Thread(
        target=model.generate,
        kwargs=dict(
            **inputs,
            max_new_tokens=int(max_tokens),
            do_sample=temperature > 0,
            temperature=max(temperature, 0.01),
            top_p=0.9,
            repetition_penalty=1.0,
            pad_token_id=tokenizer.pad_token_id,
            streamer=streamer,
        ),
    ).start()

    partial = ""
    for chunk in streamer:
        partial += chunk
        yield partial


options = dict(
    fn=chat,
    title="Dem",
    description="Türkçe sohbet modeli · Bilge-9B-Base tabanlı · Built with Bilge",
    additional_inputs=[
        gr.Textbox(label="Sistem mesajı", lines=3, value=""),
        gr.Slider(0.0, 1.2, value=0.6, step=0.05, label="Sıcaklık"),
        gr.Slider(64, 2048, value=768, step=32, label="En fazla yeni token"),
    ],
    additional_inputs_accordion=gr.Accordion("Ayarlar", open=False),
)
# Gradio 5 mesaj biçimini açıkça ister; Gradio 6'da bu ayar kalktı.
if "type" in inspect.signature(gr.ChatInterface).parameters:
    options["type"] = "messages"

gr.ChatInterface(**options).launch(share=args.share)
