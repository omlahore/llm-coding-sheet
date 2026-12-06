# The LLM coding sheet

30 from-scratch problems for AI engineer interviews: a BPE tokenizer, attention, the transformer block, sampling, a generation loop, a KV cache and LoRA. Each one is a single Python function with tests.

Solve them in the browser at [https://build-ai-from-scratch.vercel.app/sheet.html](https://build-ai-from-scratch.vercel.app/sheet.html), with nothing to install, or clone this repo and run the tests locally.

## Run locally

You need Python 3.10 or later and numpy.

```bash
pip install numpy
python check.py top_pair
```

Write your answer in the matching file under `problems/`, then run `python check.py <name>`. `python check.py` with no name runs every problem.

## The problems

### Tokenizer

| # | Problem | Solve in the browser | Solve locally |
|---|---|---|---|
| 1 | Text to bytes | [open](https://build-ai-from-scratch.vercel.app/sheet.html#to_bytes) | [`01_to_bytes.py`](problems/01_to_bytes.py) |
| 2 | Count pairs | [open](https://build-ai-from-scratch.vercel.app/sheet.html#count_pairs) | [`02_count_pairs.py`](problems/02_count_pairs.py) |
| 3 | Most common pair | [open](https://build-ai-from-scratch.vercel.app/sheet.html#top_pair) | [`03_top_pair.py`](problems/03_top_pair.py) |
| 4 | Merge a pair | [open](https://build-ai-from-scratch.vercel.app/sheet.html#merge) | [`04_merge.py`](problems/04_merge.py) |
| 5 | Train BPE | [open](https://build-ai-from-scratch.vercel.app/sheet.html#train_bpe) | [`05_train_bpe.py`](problems/05_train_bpe.py) |
| 6 | Encode | [open](https://build-ai-from-scratch.vercel.app/sheet.html#encode) | [`06_encode.py`](problems/06_encode.py) |
| 7 | Decode | [open](https://build-ai-from-scratch.vercel.app/sheet.html#decode) | [`07_decode.py`](problems/07_decode.py) |

### Attention

| # | Problem | Solve in the browser | Solve locally |
|---|---|---|---|
| 8 | Stable softmax | [open](https://build-ai-from-scratch.vercel.app/sheet.html#softmax) | [`08_softmax.py`](problems/08_softmax.py) |
| 9 | Scaled dot-product attention | [open](https://build-ai-from-scratch.vercel.app/sheet.html#attention) | [`09_attention.py`](problems/09_attention.py) |
| 10 | Causal mask | [open](https://build-ai-from-scratch.vercel.app/sheet.html#causal_mask) | [`10_causal_mask.py`](problems/10_causal_mask.py) |
| 11 | Causal attention | [open](https://build-ai-from-scratch.vercel.app/sheet.html#causal_attention) | [`11_causal_attention.py`](problems/11_causal_attention.py) |
| 12 | Split into heads | [open](https://build-ai-from-scratch.vercel.app/sheet.html#split_heads) | [`12_split_heads.py`](problems/12_split_heads.py) |
| 13 | Multi-head attention | [open](https://build-ai-from-scratch.vercel.app/sheet.html#multi_head_attention) | [`13_multi_head_attention.py`](problems/13_multi_head_attention.py) |

### Transformer block

| # | Problem | Solve in the browser | Solve locally |
|---|---|---|---|
| 14 | Token and position embeddings | [open](https://build-ai-from-scratch.vercel.app/sheet.html#embed) | [`14_embed.py`](problems/14_embed.py) |
| 15 | Layer norm | [open](https://build-ai-from-scratch.vercel.app/sheet.html#layer_norm) | [`15_layer_norm.py`](problems/15_layer_norm.py) |
| 16 | GELU | [open](https://build-ai-from-scratch.vercel.app/sheet.html#gelu) | [`16_gelu.py`](problems/16_gelu.py) |
| 17 | Feed-forward block | [open](https://build-ai-from-scratch.vercel.app/sheet.html#mlp) | [`17_mlp.py`](problems/17_mlp.py) |

### Sampling

| # | Problem | Solve in the browser | Solve locally |
|---|---|---|---|
| 18 | Greedy decoding | [open](https://build-ai-from-scratch.vercel.app/sheet.html#greedy) | [`18_greedy.py`](problems/18_greedy.py) |
| 19 | Temperature | [open](https://build-ai-from-scratch.vercel.app/sheet.html#temperature) | [`19_temperature.py`](problems/19_temperature.py) |
| 20 | Top-k filtering | [open](https://build-ai-from-scratch.vercel.app/sheet.html#top_k) | [`20_top_k.py`](problems/20_top_k.py) |
| 21 | Top-p (nucleus) filtering | [open](https://build-ai-from-scratch.vercel.app/sheet.html#top_p) | [`21_top_p.py`](problems/21_top_p.py) |
| 22 | Sample a token | [open](https://build-ai-from-scratch.vercel.app/sheet.html#sample) | [`22_sample.py`](problems/22_sample.py) |

### Generation

| # | Problem | Solve in the browser | Solve locally |
|---|---|---|---|
| 23 | Generation loop | [open](https://build-ai-from-scratch.vercel.app/sheet.html#generate) | [`23_generate.py`](problems/23_generate.py) |
| 24 | Stop token | [open](https://build-ai-from-scratch.vercel.app/sheet.html#generate_until) | [`24_generate_until.py`](problems/24_generate_until.py) |

### KV cache

| # | Problem | Solve in the browser | Solve locally |
|---|---|---|---|
| 25 | Append to the cache | [open](https://build-ai-from-scratch.vercel.app/sheet.html#cache_append) | [`25_cache_append.py`](problems/25_cache_append.py) |
| 26 | Attend from the newest token | [open](https://build-ai-from-scratch.vercel.app/sheet.html#attend_last) | [`26_attend_last.py`](problems/26_attend_last.py) |
| 27 | Attention with a KV cache | [open](https://build-ai-from-scratch.vercel.app/sheet.html#cached_attention) | [`27_cached_attention.py`](problems/27_cached_attention.py) |
| 28 | KV cache memory | [open](https://build-ai-from-scratch.vercel.app/sheet.html#kv_cache_bytes) | [`28_kv_cache_bytes.py`](problems/28_kv_cache_bytes.py) |

### LoRA

| # | Problem | Solve in the browser | Solve locally |
|---|---|---|---|
| 29 | LoRA forward pass | [open](https://build-ai-from-scratch.vercel.app/sheet.html#lora_forward) | [`29_lora_forward.py`](problems/29_lora_forward.py) |
| 30 | Merge an adapter | [open](https://build-ai-from-scratch.vercel.app/sheet.html#merge_lora) | [`30_merge_lora.py`](problems/30_merge_lora.py) |

## How the tests work

Every test was run against a reference solution, and most problems also against common wrong answers (an unstable softmax, attention without the `sqrt(d)` scale, a reshape that mixes heads, a top-p cutoff that drops the token that crosses `p`) before it went in. Floats are compared with a small tolerance, so a correct numpy answer passes.

If a test looks wrong to you, open an issue with your code and the output.

## License

MIT
