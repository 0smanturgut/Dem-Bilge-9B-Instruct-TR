#!/usr/bin/env python3
"""Dem-Bilge-9B-Instruct-TR ile terminalde sohbet.

Model dosyalarını bu klasöre indirdikten sonra (bkz. README, indir.sh):
    python chat.py
    python chat.py --device mps --temp 0.4
    python chat.py --system "Yalnızca kod yaz, açıklama yapma."
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from threading import Thread

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer

DEFAULT_MODEL = str(Path(__file__).resolve().parent)
DTYPES = {"bfloat16": torch.bfloat16, "float16": torch.float16, "float32": torch.float32}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Dem ile terminalde sohbet")
    p.add_argument("--model", default=DEFAULT_MODEL, help="model klasörü (varsayılan: bu dosyanın klasörü)")
    p.add_argument("--device", default="auto", choices=["auto", "mps", "cuda", "cpu"])
    p.add_argument("--dtype", default="bfloat16", choices=sorted(DTYPES))
    p.add_argument("--system", default=None, help="özel sistem mesajı")
    p.add_argument("--temp", type=float, default=0.6)
    p.add_argument("--top-p", type=float, default=0.9)
    p.add_argument("--max-new-tokens", type=int, default=768)
    p.add_argument("--context", type=int, default=16384, help="sohbet geçmişi için token bütçesi")
    return p.parse_args()


def pick_device(name: str) -> str:
    if name != "auto":
        return name
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def prompt_length(tokenizer, messages: list[dict[str, str]]) -> int:
    encoded = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_dict=True)
    return len(encoded["input_ids"])


def main() -> None:
    args = parse_args()
    device = pick_device(args.device)
    dtype = torch.float32 if device == "cpu" else DTYPES[args.dtype]

    if not any(Path(args.model).glob("*.safetensors")) and Path(args.model).is_dir():
        sys.exit(f"{args.model} içinde ağırlık dosyası yok. Önce `./indir.sh safetensors` ile indirin.")

    print(f"· model yükleniyor: {args.model} ({device})", file=sys.stderr)
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(args.model, dtype=dtype, device_map=device).eval()

    messages: list[dict[str, str]] = []
    if args.system:
        messages.append({"role": "system", "content": args.system})

    print("Dem hazır. Çıkmak için Ctrl+C.\n", file=sys.stderr)

    while True:
        try:
            user = input("Sen › ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not user:
            continue

        messages.append({"role": "user", "content": user})

        # Geçmiş bağlam bütçesini aşarsa en eski kullanıcı/asistan çiftlerini at.
        first = 1 if messages[0]["role"] == "system" else 0
        while len(messages) > first + 1 and prompt_length(tokenizer, messages) > args.context:
            del messages[first:first + 2]

        inputs = tokenizer.apply_chat_template(
            messages, add_generation_prompt=True, return_tensors="pt", return_dict=True
        ).to(model.device)

        streamer = TextIteratorStreamer(tokenizer, skip_prompt=True, skip_special_tokens=True)
        kwargs = dict(
            **inputs,
            max_new_tokens=args.max_new_tokens,
            do_sample=args.temp > 0,
            temperature=max(args.temp, 0.01),
            top_p=args.top_p,
            repetition_penalty=1.0,
            pad_token_id=tokenizer.pad_token_id,
            streamer=streamer,
        )
        thread = Thread(target=model.generate, kwargs=kwargs)
        thread.start()

        print("Dem › ", end="", flush=True)
        chunks: list[str] = []
        started = time.monotonic()
        for chunk in streamer:
            chunks.append(chunk)
            print(chunk, end="", flush=True)
        thread.join()

        print(f"\n   ({time.monotonic() - started:.1f} sn)\n", flush=True)
        messages.append({"role": "assistant", "content": "".join(chunks).strip()})


if __name__ == "__main__":
    main()
