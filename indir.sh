#!/usr/bin/env bash
# Dem model dosyalarını bu klasöre indirir ve SHA-256 ile doğrular.
# GGUF parçaları GitHub Releases'tan, bf16 ağırlıklar Hugging Face'ten iner.
#
#   ./indir.sh             # GGUF (Q4_K_M, ~5,5 GB): llama.cpp ve Ollama için
#   ./indir.sh safetensors # bf16 ağırlıklar (~18 GB): transformers ve vLLM için
#   ./indir.sh hepsi       # ikisi birden
#
# Yarıda kalan indirme kaldığı yerden sürer; doğru inmiş dosyalar atlanır.
# Başka bir GitHub sürümü için: DEM_SURUM=v1.0.0 ./indir.sh
set -euo pipefail

REPO="0smanturgut/Dem-Bilge-9B-Instruct-TR"
SURUM="${DEM_SURUM:-v1.0.0}"
GITHUB="https://github.com/$REPO/releases/download/$SURUM"
HF="https://huggingface.co/$REPO/resolve/main"

cd "$(dirname "$0")"

case "${1:-gguf}" in
  gguf)        desen='\.gguf$' ;;
  safetensors) desen='\.safetensors$' ;;
  hepsi)       desen='\.(gguf|safetensors)$' ;;
  *) echo "Kullanım: $0 [gguf|safetensors|hepsi]" >&2; exit 2 ;;
esac

if command -v sha256sum >/dev/null 2>&1; then SHA="sha256sum"; else SHA="shasum -a 256"; fi

saglam() { grep -E "  $1\$" SHA256SUMS.txt | $SHA -c --status - 2>/dev/null; }

for dosya in $(awk '{print $2}' SHA256SUMS.txt | grep -E "$desen"); do
  if [ -f "$dosya" ] && saglam "$dosya"; then
    echo "✓ $dosya (zaten var)"
    continue
  fi
  case "$dosya" in *.safetensors) ADRES="$HF" ;; *) ADRES="$GITHUB" ;; esac
  echo "↓ $dosya"
  if ! curl -fL --retry 5 --retry-delay 3 -C - -o "$dosya" "$ADRES/$dosya"; then
    echo "  kaldığı yerden sürmedi, baştan indiriliyor"
    rm -f "$dosya"
    curl -fL --retry 5 --retry-delay 3 -o "$dosya" "$ADRES/$dosya"
  fi
  saglam "$dosya" || { echo "✗ $dosya sağlama toplamı tutmadı; dosyayı silip yeniden deneyin." >&2; exit 1; }
  echo "✓ $dosya"
done

echo "Tamam. Dosyalar: $(pwd)"
