#!/usr/bin/env python3
"""Kaba çıkarım hızı ölçümü: prefill ve üretim token/sn.

    python benchmark.py
    python benchmark.py --device cuda --runs 5
"""

import argparse
import time
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

PROMPT = (
    "Aşağıdaki metni üç maddede özetle ve her maddeye kısa bir başlık ver:\n\n"
    "Türkiye'de ulaşım altyapısı son yirmi yılda belirgin biçimde gelişti. Yüksek hızlı tren "
    "hatları, yeni otoyollar ve havalimanları yolculuk sürelerini kısalttı. Buna karşın kent içi "
    "toplu taşımada ve kırsal bağlantılarda bölgesel farklar sürüyor. Bakım maliyetleri ve "
    "iklim koşullarına dayanıklılık, planlamanın önemli başlıkları arasında."
)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=str(Path(__file__).resolve().parent), help="model klasörü")
    p.add_argument("--device", default="auto")
    p.add_argument("--runs", type=int, default=3)
    p.add_argument("--max-new-tokens", type=int, default=128)
    args = p.parse_args()

    device = args.device
    if device == "auto":
        device = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float32 if device == "cpu" else torch.bfloat16

    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(args.model, dtype=dtype, device_map=device).eval()

    messages = [{"role": "user", "content": PROMPT}]
    inputs = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors="pt", return_dict=True
    ).to(model.device)

    if device == "cuda":
        torch.cuda.reset_peak_memory_stats()

    for run in range(args.runs):
        start = time.monotonic()
        with torch.inference_mode():
            out = model.generate(
                **inputs, max_new_tokens=args.max_new_tokens, do_sample=False,
                pad_token_id=tokenizer.pad_token_id,
            )
        elapsed = time.monotonic() - start
        new_tokens = out.shape[1] - inputs["input_ids"].shape[1]
        print(
            f"tur {run + 1}: {inputs['input_ids'].shape[1]} prefill + {new_tokens} üretim tokeni, "
            f"{elapsed:.2f} sn, {new_tokens / elapsed:.1f} token/sn"
        )

    if device == "cuda":
        print(f"tepe bellek: {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")


if __name__ == "__main__":
    main()
