<a href="https://build-ai-from-scratch.vercel.app/sheet.html"><img src="assets/banner.png" alt="The LLM coding sheet: a BPE tokenizer merging the words low, lower, lowest, new, newer, newest into tokens" width="100%"></a>

<h1 align="center">The LLM coding sheet</h1>

<p align="center">
30 from-scratch problems for AI engineer interviews.<br>
Write a tokenizer, attention, sampling, a KV cache and LoRA yourself, one Python function at a time.
</p>

<p align="center">
<a href="https://build-ai-from-scratch.vercel.app/sheet.html"><img src="https://img.shields.io/badge/problems-30-f8a93a?style=flat-square" alt="30 problems"></a>
<img src="https://img.shields.io/badge/python-3.10%2B-7a55d8?style=flat-square" alt="Python 3.10+">
<img src="https://img.shields.io/badge/needs-numpy-7a55d8?style=flat-square" alt="needs numpy">
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-16141f?style=flat-square" alt="MIT license"></a>
</p>

<p align="center">
<a href="https://build-ai-from-scratch.vercel.app/sheet.html"><b>Solve in the browser</b></a> ·
<a href="#run-locally"><b>Run locally</b></a> ·
<a href="#the-problems"><b>All 30 problems</b></a> ·
<a href="#how-the-tests-work"><b>How the tests work</b></a>
</p>

## What you build

The problems go in order. Each module uses what you wrote in the one before it, so by the end you have the main pieces of a small language model, written by you.

| Module | Problems | What you write |
|---|---|---|
| **Tokenizer** | 1 to 7 | Train a byte-level BPE tokenizer, then encode and decode text with it. |
| **Attention** | 8 to 13 | Stable softmax and causal masking, built up to multi-head attention. |
| **Transformer block** | 14 to 17 | Token and position embeddings, layer norm, GELU and the feed-forward block. |
| **Sampling** | 18 to 22 | Greedy decoding, temperature, top-k and top-p, then sampling a token. |
| **Generation** | 23 to 24 | The generation loop, and stopping it on a stop token. |
| **KV cache** | 25 to 28 | Cache keys and values, attend from the newest token, and work out the cache's memory. |
| **LoRA** | 29 to 30 | The LoRA forward pass, and merging the adapter back into the weights. |

## Solve in the browser

Open the [sheet](https://build-ai-from-scratch.vercel.app/sheet.html), pick a problem and write the function. Python and numpy run inside your browser, so there is nothing to install and no sign-up. Your code and progress stay in that browser.

<img src="assets/demo.gif" alt="Writing merge() on the sheet: the first run fails 3 of 4 tests, one line is fixed, and all 4 pass" width="100%">

When a test fails, you see the input, what your function should have returned, and what it actually returned:

<img src="assets/fail.png" alt="A failing test showing input, expected and got, with a hint below" width="100%">

## Run locally

You need Python 3.10 or later and numpy.

```bash
git clone https://github.com/omlahore/llm-coding-sheet
cd llm-coding-sheet
pip install numpy
python check.py top_pair
```

Write your answer in the matching file under `problems/`, then run `python check.py <name>`. Running `python check.py` with no name checks every problem.

## The problems

### Tokenizer

| # | Problem | XP | Browser | Local file |
|---:|---|---:|---|---|
| 1 | Text to bytes | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#to_bytes) | [`01_to_bytes.py`](problems/01_to_bytes.py) |
| 2 | Count pairs | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#count_pairs) | [`02_count_pairs.py`](problems/02_count_pairs.py) |
| 3 | Most common pair | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#top_pair) | [`03_top_pair.py`](problems/03_top_pair.py) |
| 4 | Merge a pair | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#merge) | [`04_merge.py`](problems/04_merge.py) |
| 5 | Train BPE | 20 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#train_bpe) | [`05_train_bpe.py`](problems/05_train_bpe.py) |
| 6 | Encode | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#encode) | [`06_encode.py`](problems/06_encode.py) |
| 7 | Decode | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#decode) | [`07_decode.py`](problems/07_decode.py) |

### Attention

| # | Problem | XP | Browser | Local file |
|---:|---|---:|---|---|
| 8 | Stable softmax | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#softmax) | [`08_softmax.py`](problems/08_softmax.py) |
| 9 | Scaled dot-product attention | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#attention) | [`09_attention.py`](problems/09_attention.py) |
| 10 | Causal mask | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#causal_mask) | [`10_causal_mask.py`](problems/10_causal_mask.py) |
| 11 | Causal attention | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#causal_attention) | [`11_causal_attention.py`](problems/11_causal_attention.py) |
| 12 | Split into heads | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#split_heads) | [`12_split_heads.py`](problems/12_split_heads.py) |
| 13 | Multi-head attention | 20 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#multi_head_attention) | [`13_multi_head_attention.py`](problems/13_multi_head_attention.py) |

### Transformer block

| # | Problem | XP | Browser | Local file |
|---:|---|---:|---|---|
| 14 | Token and position embeddings | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#embed) | [`14_embed.py`](problems/14_embed.py) |
| 15 | Layer norm | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#layer_norm) | [`15_layer_norm.py`](problems/15_layer_norm.py) |
| 16 | GELU | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#gelu) | [`16_gelu.py`](problems/16_gelu.py) |
| 17 | Feed-forward block | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#mlp) | [`17_mlp.py`](problems/17_mlp.py) |

### Sampling

| # | Problem | XP | Browser | Local file |
|---:|---|---:|---|---|
| 18 | Greedy decoding | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#greedy) | [`18_greedy.py`](problems/18_greedy.py) |
| 19 | Temperature | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#temperature) | [`19_temperature.py`](problems/19_temperature.py) |
| 20 | Top-k filtering | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#top_k) | [`20_top_k.py`](problems/20_top_k.py) |
| 21 | Top-p (nucleus) filtering | 20 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#top_p) | [`21_top_p.py`](problems/21_top_p.py) |
| 22 | Sample a token | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#sample) | [`22_sample.py`](problems/22_sample.py) |

### Generation

| # | Problem | XP | Browser | Local file |
|---:|---|---:|---|---|
| 23 | Generation loop | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#generate) | [`23_generate.py`](problems/23_generate.py) |
| 24 | Stop token | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#generate_until) | [`24_generate_until.py`](problems/24_generate_until.py) |

### KV cache

| # | Problem | XP | Browser | Local file |
|---:|---|---:|---|---|
| 25 | Append to the cache | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#cache_append) | [`25_cache_append.py`](problems/25_cache_append.py) |
| 26 | Attend from the newest token | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#attend_last) | [`26_attend_last.py`](problems/26_attend_last.py) |
| 27 | Attention with a KV cache | 20 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#cached_attention) | [`27_cached_attention.py`](problems/27_cached_attention.py) |
| 28 | KV cache memory | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#kv_cache_bytes) | [`28_kv_cache_bytes.py`](problems/28_kv_cache_bytes.py) |

### LoRA

| # | Problem | XP | Browser | Local file |
|---:|---|---:|---|---|
| 29 | LoRA forward pass | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#lora_forward) | [`29_lora_forward.py`](problems/29_lora_forward.py) |
| 30 | Merge an adapter | 10 | [solve](https://build-ai-from-scratch.vercel.app/sheet.html#merge_lora) | [`30_merge_lora.py`](problems/30_merge_lora.py) |

## How the tests work

Every test was run against a reference solution, and most problems also against common wrong answers (an unstable softmax, attention without the `sqrt(d)` scale, a reshape that mixes heads, a top-p cutoff that drops the token that crosses `p`) before it went in. Floats are compared with a small tolerance, so a correct numpy answer passes.

If a test looks wrong to you, [open an issue](https://github.com/omlahore/llm-coding-sheet/issues/new) with your code and the output.

## License

[MIT](LICENSE)
