<div align="center">

# Dem-Bilge-9B-Instruct-TR

**Kendi bilgisayarınızda çalışan, Türkçe konuşan açık bir sohbet asistanı**

[![Sürüm](https://img.shields.io/github/v/release/0smanturgut/Dem-Bilge-9B-Instruct-TR?label=s%C3%BCr%C3%BCm)](https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR/releases/latest)
[![Lisans](https://img.shields.io/badge/lisans-bilge--community--1.0-blue)](./LICENSE)
[![Built with Bilge](https://img.shields.io/badge/Built%20with-Bilge-c8102e)](https://bilge.gov.tr/license)
[![GGUF](https://img.shields.io/badge/GGUF-Q4__K__M%20%C2%B7%205%2C5%20GB-555)](#llamacpp)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Dem--Bilge--9B--Instruct--TR-ffcc4d)](https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR)
[![Deneyin: demasistan.com](https://img.shields.io/badge/deneyin-demasistan.com-1f1f1f)](https://demasistan.com)

</div>

> **Built with Bilge** · <https://bilge.gov.tr/license>
>
> **Dem-Bilge-9B-Instruct-TR bağımsız bir çalışmadır; TÜBİTAK tarafından test edilmemiş ve onaylanmamıştır.**
>
> Bu model, TÜBİTAK BİLGEM'in geliştirdiği Bilge-9B-Base modelinden türetilmiştir. Resmî bir Bilge
> sürümü değildir ve TÜBİTAK veya TÜBİTAK BİLGEM ile bağlantılı değildir.

**Dem**, TÜBİTAK BİLGEM'in Bilge-9B-Base modelinin Türkçe talimat ve çok turlu sohbet verisiyle
ince ayarlanmış, 9 milyar parametreli bir sürümüdür.

Bu depo, modeli kullanıma hazır bir asistana dönüştürür: modele **Dem** adını ve kimliğini veren
sohbet şablonu, llama.cpp ve Ollama için hazır GGUF dosyaları, indirip doğrulayan bir betik,
terminal ve tarayıcı arayüzleri.

**Kurmadan denemek isterseniz:** bu model, [demasistan.com](https://demasistan.com) adresindeki ücretsiz ve üyeliksiz
Türkçe yapay zekâ sohbet sitesi **Dem**'de çalışıyor. Tarayıcıdan açıp yazmanız yeterli.

```mermaid
flowchart LR
    A["Bilge-9B-Base<br/>TÜBİTAK BİLGEM"] -->|"Türkçe talimat ve sohbet ince ayarı"| B["Türkçe sohbet modeli"]
    B -->|"Dem kimliği · GGUF · Ollama · betikler"| C["Dem-Bilge-9B-Instruct-TR<br/>Osman Turgut"]
```

## Bir bakışta

| | |
|---|---|
| Temel model | [Bilge-9B-Base](https://huggingface.co/BILGEM-AI/Bilge-9B-base) · TÜBİTAK BİLGEM |
| Sohbet eğitimi | Türkçe talimat ve çok turlu sohbet verisiyle ince ayar |
| Bu depo | Dem kimliği, sohbet şablonu, GGUF paketi, Ollama tanımı, betikler · Osman Turgut |
| Parametre | 9,03 milyar (36 katman, `Qwen3ForCausalLM` yapısı) |
| Bağlam penceresi | 40.960 token |
| Sohbet biçimi | ChatML (`<\|im_start\|>` … `<\|im_end\|>`) |
| Dosyalar | GGUF Q4_K_M, 5,5 GB · bf16 safetensors, 18 GB |
| Lisans | [`bilge-community-1.0`](./LICENSE) |
| Canlı deneme | [demasistan.com](https://demasistan.com) · ücretsiz, üyeliksiz sohbet sitesi |

## Hızlı başlangıç

### 1. Depoyu ve model dosyalarını indirin

Model dosyaları git deposunda değildir: GGUF parçaları [Releases](https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR/releases/latest)
sayfasında, bf16 ağırlıklar [Hugging Face](https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR)'te durur. `indir.sh` onları oradan indirir, yarıda
kalan indirmeyi sürdürür ve her dosyayı SHA-256 toplamıyla doğrular.

```bash
git clone https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR.git
cd Dem-Bilge-9B-Instruct-TR
./indir.sh               # GGUF, 5,5 GB: llama.cpp ve Ollama için
./indir.sh safetensors   # bf16 ağırlıklar, 18 GB: transformers ve vLLM için
```

| Ne kullanacaksınız? | İndirin | Gereken bellek (yaklaşık) |
|---|---|---|
| llama.cpp, Ollama | `./indir.sh` | 8 GB boş bellek (Apple Silicon'da birleşik bellek) |
| transformers, vLLM | `./indir.sh safetensors` | 20 GB+ GPU belleği |

### 2. Çalıştırın

> **Kısa yol:** Depoyu indirmeden de çalıştırabilirsiniz:
> `ollama run hf.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF` ya da
> `llama-server -hf 0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF --jinja -c 16384`

#### llama.cpp

Üç GGUF parçası aynı klasörde olsun; ilk parçayı vermeniz yeterli, llama.cpp kalanları kendisi bulur.

```bash
llama-server -m Dem-Bilge-9B-Instruct-TR-Q4_K_M-00001-of-00003.gguf --jinja -c 16384
```

Ardından tarayıcıda <http://127.0.0.1:8080> adresini açın ya da OpenAI uyumlu
`/v1/chat/completions` uç noktasını kullanın. Terminalde sohbet için `llama-cli` aynı
parametrelerle çalışır. `--jinja`, GGUF dosyasının içindeki Dem sohbet şablonunun
kullanılmasını sağlar. llama.cpp'yi macOS'ta `brew install llama.cpp` ile kurabilirsiniz.

#### Ollama

Önce parçaları deponun kökünde tek bir `dem.gguf` dosyasında birleştirin:

```bash
llama-gguf-split --merge Dem-Bilge-9B-Instruct-TR-Q4_K_M-00001-of-00003.gguf dem.gguf
ollama create dem -f ollama/Modelfile
ollama run dem
```

#### transformers

```bash
pip install "transformers>=5" torch accelerate
python chat.py                      # terminalde sohbet
pip install gradio && python app.py # tarayıcıda sohbet: http://127.0.0.1:7860
```

Kendi kodunuzda:

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_dir = "."  # ./indir.sh safetensors ile ağırlıkları indirdiğiniz klasör
tokenizer = AutoTokenizer.from_pretrained(model_dir)
model = AutoModelForCausalLM.from_pretrained(model_dir, dtype=torch.bfloat16, device_map="auto")

messages = [{"role": "user", "content": "Fotosentezi 10 yaşındaki bir çocuğa 3 cümleyle anlat."}]
inputs = tokenizer.apply_chat_template(
    messages, add_generation_prompt=True, return_tensors="pt", return_dict=True
).to(model.device)

with torch.inference_mode():
    out = model.generate(**inputs, max_new_tokens=512, do_sample=True, temperature=0.6, top_p=0.9)

print(tokenizer.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

#### vLLM

```bash
vllm serve . --served-model-name dem --max-model-len 32768
```

## Örnek konuşmalar

Aşağıdaki yanıtlar bu depodaki GGUF (Q4_K_M) dosyasından, llama.cpp ile önerilen ayarlarla
(`temperature=0.6`, `top_p=0.9`) alınmış, olduğu gibi aktarılmıştır.

> **Kullanıcı:** Kendini kısaca tanıt.
>
> **Dem:** Merhaba! Dem, Türkçe konuşan bir sohbet asistanıyım. Sorularını yanıtlayabilir, metin yazmana yardım edebilir ve günlük konularda seninle sohbet edebilirim.

> **Kullanıcı:** Seni kim geliştirdi?
>
> **Dem:** Beni Osman Turgut hazırladı. TÜBİTAK BİLGEM'in Bilge-9B-Base modelinin Türkçe sohbet için ince ayarlanmış bir sürümüyle çalışıyorum.

> **Kullanıcı:** 1.250 liralık bir ceket yüzde 20 indirimli olursa kaç lira olur?
>
> **Dem:** Ceketin indirimli fiyatını bulmak için önce indirim tutarını hesaplayalım: 1.250 × 0,20 = 250 lira. Sonra bu tutarı ana fiyattan çıkarırsak 1.250 − 250 = 1.000 lira eder. Yani ceket **1.000 TL** olur.

> **Kullanıcı:** Fotosentezi 10 yaşındaki bir çocuğa 3 cümleyle anlat.
>
> **Dem:** Bitkiler yapraklarıyla güneş ışığını yakalar. Bu ışık sayesinde su ve karbondioksitten şeker üretirler. Bu sırada havaya oksijen verirler, yani bizim nefes almamızı sağlarlar.

<details>
<summary><b>Resmî e-posta yazma</b></summary>

> **Kullanıcı:** Bu metni resmî bir e-postaya çevir: 'yarın toplantı var, gelemeyeceğim.'
>
> **Dem:**
>
> Konu: Toplantı Katılımı Hakkında
>
> Sayın [Ad Soyad],
>
> Yarın planlanan toplantıya katılamayacağım. Konuyla ilgili gerekli bilgileri daha sonra ileteceğim.
>
> Saygılarımla,<br>
> [Adınız Soyadınız]

</details>

<details>
<summary><b>Kod yazma</b></summary>

> **Kullanıcı:** Bir Python fonksiyonu yaz: verilen listedeki tekrar eden elemanları sırayı bozmadan tekilleştirsin. Kısa bir docstring ve bir kullanım örneği ekle.
>
> **Dem:**
>
> ```python
> def tekrarlari_kaldir(liste):
>     """Listedeki tekrar eden elemanları sırayı bozmadan kaldırır."""
>     gorulenler = set()
>     sonuc = []
>     for eleman in liste:
>         if eleman not in gorulenler:
>             gorulenler.add(eleman)
>             sonuc.append(eleman)
>     return sonuc
>
> # Kullanım örneği
> sayilar = [3, 1, 2, 3, 4, 2, 1, 5]
> print(tekrarlari_kaldir(sayilar))
> # Çıktı: [3, 1, 2, 4, 5]
> ```
>
> - `gorulenler` seti, daha önce görülen elemanları takip eder.
> - `sonuc` listesi, sırayı koruyarak yalnızca yeni elemanları ekler.
> - Zaman karmaşıklığı O(n), ek bellek kullanımı O(n).

</details>

## Kimlik ve sohbet şablonu

Sohbet şablonu ([`chat_template.jinja`](./chat_template.jinja)) `tokenizer_config.json` dosyasında ve GGUF
dosyasının içinde de bulunur; transformers, vLLM ve llama.cpp onu kendiliğinden kullanır.

- **Sistem mesajı vermezseniz** şablon varsayılan bir sistem mesajı ekler: model kendini Dem olarak
  tanıtır. Kim geliştirdi ya da hangi modeli kullanıyor diye sorulursa Osman Turgut'un hazırladığını
  ve Bilge-9B-Base'in Türkçe sohbet için ince ayarlanmış bir sürümüyle çalıştığını söyler.
  TÜBİTAK'ın resmî modeli olduğunu söylemez.
- **Kendi sistem mesajınızı verirseniz** o kullanılır ve sonuna tek bir satır eklenir: talimatlarınız
  modele başka bir ad ya da rol vermiyorsa adı Dem'dir. Böylece kendi karakterinizi tanımlayabilirsiniz.
- Birden çok sistem mesajı sırayla birleştirilir. Üretim `<|im_end|>` (id 1) ile durur.

Yerel denemede (Q4_K_M, 10 kimlik sorusu, her biri 3 kez) model 30 yanıtın hepsinde adını Dem olarak
verdi; rol verildiğinde rolün adını kullandı.

**Önerilen ayarlar:** `temperature=0.6`, `top_p=0.9`, tekrar cezası `1.0` (kapalı). Kesin yanıt
gereken işlerde sıcaklığı `0.2–0.4` aralığına indirebilirsiniz.

Kendi istemcinizi yazıyorsanız turları şu biçimde kurun:

```text
<|im_start|>system
Sen yardımsever bir asistansın.<|im_end|>
<|im_start|>user
Merhaba!<|im_end|>
<|im_start|>assistant
```

## Eğitim

Dem, Bilge-9B-Base üzerine Türkçe talimat ve çok turlu sohbet verisiyle yapılmış bir ince ayarın
ağırlıklarını kullanır. İnce ayar bir topluluk geliştiricisinin çalışmasıdır; ağırlıklar değiştirilmeden,
Bilge lisansı kapsamında dağıtılır. Bu depodaki katkı sohbet şablonu ve Dem kimliği, GGUF paketi, Ollama
tanımı ve betiklerdir (ayrıntılı liste: [NOTICE](./NOTICE)).

## Dosyalar

**Git deposunda**

| Dosya | Açıklama |
|---|---|
| `chat_template.jinja` | Dem sohbet şablonu |
| `config.json`, `generation_config.json` | model yapısı ve önerilen üretim ayarları |
| `tokenizer.json`, `tokenizer_config.json` | tokenizer (şablon dahil) |
| `model.safetensors.index.json` | ağırlık parçalarının dizini |
| `indir.sh` | model dosyalarını Releases'tan ve Hugging Face'ten indirip doğrular |
| `chat.py`, `app.py` | terminal ve tarayıcı sohbet arayüzleri |
| `benchmark.py` | hız ölçümü |
| `ollama/Modelfile` | Ollama tanımı |
| `SHA256SUMS.txt` | model dosyalarının SHA-256 toplamları |
| `LICENSE`, `NOTICE`, `TRADEMARK.md` | lisans, bildirimler, adlandırma kuralları |

**[Releases](https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR/releases/latest) sayfasında**

| Dosya | Boyut |
|---|---|
| `Dem-Bilge-9B-Instruct-TR-Q4_K_M-0000{1,2,3}-of-00003.gguf` | 5,5 GB (3 parça) |
**[Hugging Face](https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR) sayfasında**

| Dosya | Boyut |
|---|---|
| `model-000{01…11}-of-00011.safetensors` | 18,1 GB (11 parça) |

Tek dosya GGUF (Ollama ve `llama-server -hf` için): [Dem-Bilge-9B-Instruct-TR-GGUF](https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF).

GitHub'da her dosya 2 GiB'ı aşamadığı için GGUF parçalıdır. Elle indirdiyseniz doğrulamak için:

```bash
shasum -a 256 -c SHA256SUMS.txt --ignore-missing
```

<details>
<summary><b>Başka bir nicemleme üretmek (Q5_K_M, Q8_0…)</b></summary>

```bash
./indir.sh safetensors
git clone https://github.com/ggml-org/llama.cpp
python llama.cpp/convert_hf_to_gguf.py . --outtype bf16 --outfile dem-bf16.gguf
llama-quantize dem-bf16.gguf Dem-Bilge-9B-Instruct-TR-Q8_0.gguf Q8_0
```

bf16 ara dosyası yaklaşık 18 GB yer kaplar; iş bitince silebilirsiniz.

</details>

## Bilinen sınırlar

- 9 milyarlık bir modeldir: yanlış bilgi üretebilir, uzun hesaplarda hata yapabilir. Önemli
  bilgileri ve hesapları doğrulayın.
- İnternete erişmez; güncel olaylar, fiyatlar ve hava durumu hakkında bilgisi yoktur.
- Türkçe veriyle eğitildi; diğer dillerde zayıf kalabilir.
- Q4_K_M nicemlemesi bf16 ağırlıklara göre biraz daha düşük kalite verir.
- GGUF dosyası, eski llama.cpp ve Ollama sürümleriyle de çalışsın diye genel `llama-bpe` metin
  bölücü ayarını kullanır. Bazı metinler özgün tokenizer'dan bir token farkla bölünebilir
  (denediğimiz 8 metnin 6'sı birebir aynıydı).
- Sağlık, hukuk ve para konularında uzman görüşünün yerini tutmaz.

## Lisans

Model [TÜBİTAK Bilge Community License](https://bilge.gov.tr/license) (`bilge-community-1.0`)
kapsamındadır: tam metin [LICENSE](./LICENSE), bildirimler [NOTICE](./NOTICE), ad kullanım kuralları
[TRADEMARK.md](./TRADEMARK.md). Modeli dağıtırken "Built with Bilge" bildirimini ve lisans
bağlantısını koruyun. Eğitim veri setleri kendi lisanslarına tabidir.

## Teşekkür

- **TÜBİTAK BİLGEM**: Bilge-9B-Base modelini herkese açık yayımladığı için.
- **[merterbak](https://huggingface.co/merterbak)**: sohbet modelini geliştirdiği için.
- **llama.cpp** topluluğu.

## Atıf

```bibtex
@misc{dem-bilge-9b-instruct-tr,
  title  = {Dem-Bilge-9B-Instruct-TR},
  author = {Turgut, Osman},
  year   = {2026},
  note   = {Bilge-9B-Base (TÜBİTAK BİLGEM) tabanlı Türkçe sohbet modeli},
  url    = {https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR}
}
```

---

<details>
<summary><b>English summary</b></summary>

**Dem** is an open Turkish chat assistant you can run locally: a Turkish instruction and multi-turn
chat fine-tune of TÜBİTAK BİLGEM's [Bilge-9B-Base](https://huggingface.co/BILGEM-AI/Bilge-9B-base).
The fine-tune is the work of a community developer and is redistributed unchanged under the
Bilge Community License. This repository adds a chat template that gives the assistant the name "Dem",
ready-made GGUF (Q4_K_M) files for llama.cpp and Ollama, a download and checksum script, and terminal
and web chat scripts. GGUF parts are attached to the
[latest release](https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR/releases/latest) and the bf16
weights are on [Hugging Face](https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR); run `./indir.sh` (GGUF) or `./indir.sh safetensors` (bf16) to
fetch and verify them, or `ollama run hf.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF`.

Built with Bilge · <https://bilge.gov.tr/license>. This is an independent work; it has not been tested
or approved by TÜBİTAK. It is not an official Bilge release and is not affiliated with TÜBİTAK or
TÜBİTAK BİLGEM.

</details>
