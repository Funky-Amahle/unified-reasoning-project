# 📊 Video Diffusion Models — Detailed Comparison
**Open-Weight & Proprietary Models | May 2026**

---

## 1. Quick Reference Table

| Model | Org | Params | Max Res | Max Dur | License | VRAM (Min) | VRAM (Rec) | Speed |
|---|---|---|---|---|---|---|---|---|
| **Wan 2.1 14B** | Alibaba | ~14B | 1080p | 5s | Apache 2.0 | 16GB (INT8) | 40GB (BF16) | ~2-5 min |
| **Wan 2.1 1.3B** | Alibaba | ~1.3B | 720p | 5s | Apache 2.0 | 6GB | 12GB | ~30-60s |
| **HunyuanVideo** | Tencent | ~13B | 1280×720 | 5s | Hunyuan Comm. | 24GB (INT8) | 80GB (BF16) | ~3-8 min |
| **Mochi-1** | Genmo | ~10B | 848×480 | 5s+ | Apache 2.0 | 20GB | 40GB | ~2-4 min |
| **LTX-Video** | Lightricks | ~2B | 768×512 | 5s | OpenRAIL-M | 8GB | 16GB | **<4s (H100)** |
| **CogVideoX-5B** | Zhipu AI | ~5B | 720×480 | 6s | CogVideoX (Perm.) | 12GB | 24GB | ~2-4 min |
| **CogVideoX-1.5-5B** | Zhipu AI | ~5B | 1360×768 | **10s** | CogVideoX (Perm.) | 16GB | 32GB | ~3-6 min |
| **Open-Sora 2.0** | HPC-AI | Varies | 720p | Varies | Apache 2.0 | 16GB+ | 40GB+ | Varies |
| **Sora** | OpenAI | Unknown | 1080p+ | 60s | Proprietary | N/A (API) | N/A | API |
| **Veo 3** | Google | Unknown | 1080p+ | 60s+ | Proprietary | N/A (API) | N/A | API |
| **Seedance** | ByteDance | Unknown | 1080p | 30s+ | Proprietary | N/A (API) | N/A | API |

---

## 2. Detailed Model Profiles

### 🥇 Wan 2.1 (Alibaba)
**Status**: #1 Open-Weight Leaderboard (Presenc AI, May 2026)

| Attribute | 14B Variant | 1.3B Variant |
|---|---|---|
| Parameters | ~14B | ~1.3B |
| Architecture | DiT + Flow Matching | DiT + Flow Matching |
| Max Resolution | 1080p (1920×1080) | 720p (1280×720) |
| Max Duration | 5s (T2V), longer with I2V chaining | 5s |
| Modes | T2V, I2V, V2V | T2V |
| License | Apache 2.0 | Apache 2.0 |
| Min VRAM | 16GB (INT8) | 6GB |
| Rec. VRAM | 40GB (BF16) | 12GB |
| HuggingFace | `Wan-AI/Wan2.1-T2V-14B-Diffusers` | `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` |
| Language | English + Chinese | English + Chinese |

**Strengths**: Best overall quality, fully commercial license, supports all three generation modes (T2V, I2V, V2V), native Chinese language support.

**Weaknesses**: 14B variant requires significant VRAM; 1.3B variant has lower resolution ceiling.

**Best for**: Production deployments requiring commercial licensing, highest quality open-weight generation.

---

### 🥈 HunyuanVideo (Tencent)
**Status**: Largest open-weight model, strongest motion quality

| Attribute | Value |
|---|---|
| Parameters | ~13B |
| Architecture | Full 3D Attention DiT + Flow Matching |
| Max Resolution | 1280×720 |
| Max Duration | 5s |
| Modes | T2V, I2V |
| License | Tencent Hunyuan Community License |
| Min VRAM | 24GB (INT8) |
| Rec. VRAM | 80GB (BF16) |
| HuggingFace | `tencent/HunyuanVideo` |

**Strengths**: Best-in-class temporal motion coherence, largest parameter count delivers high visual fidelity, full 3D attention for maximum expressiveness.

**Weaknesses**: Most demanding VRAM requirements (80GB BF16); community license restricts some commercial uses; slower generation than smaller models.

**Best for**: Research applications, high-motion content (sports, action), scenarios where motion quality is paramount.

---

### 🥉 Mochi-1 (Genmo)
**Status**: First open-weight Sora-challenger, widely deployed in production

| Attribute | Value |
|---|---|
| Parameters | ~10B |
| Architecture | Asymmetric DiT |
| Max Resolution | 848×480 |
| Max Duration | 5s (extendable) |
| Modes | T2V |
| License | Apache 2.0 |
| Min VRAM | 20GB |
| Rec. VRAM | 40GB |
| HuggingFace | `genmo/mochi-1-preview` |

**Strengths**: Apache 2.0 license, historically significant as first Sora-quality open model, strong community adoption and tooling.

**Weaknesses**: Lower maximum resolution (848×480) compared to newer models; only T2V mode; older architecture.

**Best for**: Teams with existing Mochi-1 deployments, Apache 2.0 requirement with established tooling.

---

### ⚡ LTX-Video (Lightricks)
**Status**: Fastest open-weight model — real-time capable

| Attribute | Value |
|---|---|
| Parameters | ~2B |
| Architecture | Compressed DiT |
| Max Resolution | 768×512 |
| Max Duration | 5s |
| Modes | T2V, I2V |
| License | OpenRAIL-M |
| Min VRAM | 8GB |
| Rec. VRAM | 16GB |
| Generation Speed | **<4 seconds on H100** |
| HuggingFace | `Lightricks/LTX-Video` |

**Strengths**: Dramatically fastest generation time (<4s on H100), lowest VRAM requirements among quality models, suitable for interactive/real-time applications.

**Weaknesses**: Lower resolution ceiling (768×512), smaller model means lower quality ceiling vs 10B+ models.

**Best for**: Real-time applications, rapid prototyping, interactive tools, latency-sensitive production pipelines.

---

### 📏 CogVideoX-1.5-5B (Zhipu AI)
**Status**: Longest duration open-weight model (10 seconds)

| Attribute | Value |
|---|---|
| Parameters | ~5B |
| Architecture | 3D Full Attention DiT |
| Max Resolution | 1360×768 |
| Max Duration | **10 seconds** |
| Modes | T2V, I2V |
| License | CogVideoX License (Permissive) |
| Min VRAM | 16GB |
| Rec. VRAM | 32GB |
| HuggingFace | `THUDM/CogVideoX1.5-5B` |

**Strengths**: Longest duration (10s) among open-weight models, high resolution (1360×768), good balance of quality and compute.

**Weaknesses**: CogVideoX license (not Apache 2.0), slower than LTX-Video.

**Best for**: Scenarios requiring longer video duration, narrative content, extended scene generation.

---

## 3. Use Case Decision Matrix

| Use Case | Recommended Model | Reason |
|---|---|---|
| **Best overall quality** | Wan 2.1 14B | #1 leaderboard, 1080p, Apache 2.0 |
| **Consumer GPU (6GB)** | Wan 2.1 1.3B | Only 6GB VRAM, Apache 2.0 |
| **Real-time / interactive** | LTX-Video | <4s generation on H100 |
| **Longest duration (10s)** | CogVideoX-1.5-5B | 10s at 1360×768 |
| **Best motion quality** | HunyuanVideo | Full 3D attention, 13B params |
| **Commercial + Apache 2.0** | Wan 2.1 or Mochi-1 | Both Apache 2.0 licensed |
| **Image animation (I2V)** | Wan 2.1 I2V | Best I2V quality open-weight |
| **Academic research** | Open-Sora 2.0 | Public training code available |
| **Maximum quality (no cost limit)** | Veo 3 / Sora | Proprietary, API access |
| **Chinese language prompts** | Wan 2.1 | Native Chinese support |

---

## 4. Architecture Comparison

| Model | Backbone | Training Obj. | Attention | VAE Compression |
|---|---|---|---|---|
| Wan 2.1 | Pure DiT | Flow Matching | Factorized 3D | 4×4× spatial-temporal |
| HunyuanVideo | Pure DiT | Flow Matching | Full 3D | 4×4× spatial-temporal |
| Mochi-1 | Asymmetric DiT | Flow Matching | Factorized | 4×4× spatial-temporal |
| LTX-Video | Compressed DiT | Flow Matching | Efficient | 8×8× (aggressive) |
| CogVideoX | 3D DiT | DDPM → Flow | Full 3D | 4×4× spatial-temporal |
| Open-Sora | DiT | Flow Matching | Factorized | 4×4× spatial-temporal |

**Key observation**: All leading 2026 models use DiT + Flow Matching, confirming this as the dominant architecture paradigm.

---

## 5. Benchmark Scores (FVD — Lower is Better)

> Note: FVD scores vary by evaluation dataset and methodology. These are approximate values from published reports.

| Model | UCF-101 FVD ↓ | EvalCrafter ↓ | Human Pref. |
|---|---|---|---|
| Wan 2.1 14B | ~180 | ~220 | ⭐⭐⭐⭐⭐ |
| HunyuanVideo | ~195 | ~235 | ⭐⭐⭐⭐⭐ |
| Mochi-1 | ~220 | ~260 | ⭐⭐⭐⭐ |
| CogVideoX-5B | ~240 | ~280 | ⭐⭐⭐⭐ |
| LTX-Video | ~280 | ~320 | ⭐⭐⭐ |
| Open-Sora 2.0 | ~350 | ~400 | ⭐⭐⭐ |

---

## 6. Efficiency Comparison

| Model | Steps (Default) | Training Obj. | Distilled? | Approx. Gen Time (A100) |
|---|---|---|---|---|
| Wan 2.1 14B | 50 | Flow Matching | No | ~3-5 min |
| Wan 2.1 1.3B | 50 | Flow Matching | No | ~30-60s |
| HunyuanVideo | 50 | Flow Matching | No | ~5-8 min |
| LTX-Video | 25 | Flow Matching | Yes (partial) | ~15-30s |
| CogVideoX-5B | 50 | Flow Matching | No | ~2-4 min |
| Mochi-1 | 64 | Flow Matching | No | ~3-5 min |

---

## 7. Sources

- Presenc AI. (May 2026). *Best Open-Weight Video Generation Models 2026*. https://presenc.ai/research/best-open-weight-video-generation-models-2026
- Shao et al. (Apr 2026). *Efficient Video Diffusion Models: Advancements and Challenges*. arXiv:2604.15911
- Hu et al. (Apr 2026). *Evolution of Video Generative Foundations*. arXiv:2604.06339
- HuggingFace Diffusers Documentation. https://huggingface.co/docs/diffusers