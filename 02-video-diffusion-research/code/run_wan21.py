"""
ResearchMind Video Diffusion — Wan 2.1 Runnable Code
Wan 2.1 by Alibaba — #1 Open-Weight Video Model (May 2026)
============================================================
Requirements:
    pip install diffusers transformers accelerate torch
    pip install imageio imageio-ffmpeg sentencepiece

Hardware:
    Wan 2.1 1.3B: ~6GB VRAM  — consumer GPU (RTX 3060+)
    Wan 2.1 14B:  ~16GB VRAM (INT8) / ~40GB (BF16)

License: Apache 2.0 — fully commercial use permitted
"""

import torch
from diffusers import WanPipeline, WanImageToVideoPipeline
from diffusers.utils import export_to_video, load_image


# ─────────────────────────────────────────────────────────────
# EXAMPLE 1: Wan 2.1 1.3B — Consumer GPU Text-to-Video
# ─────────────────────────────────────────────────────────────
def generate_wan_small(
    prompt: str,
    negative_prompt: str = "low quality, blurry, distorted, watermark",
    output_path: str = "output_wan_small.mp4",
    num_frames: int = 81,           # ~5 seconds at 16fps
    guidance_scale: float = 5.0,
    num_inference_steps: int = 50,
    width: int = 832,
    height: int = 480,
    seed: int = 42,
):
    """
    Generate video using Wan 2.1 1.3B — runs on 6GB VRAM.
    Best for development, prototyping, and consumer GPU deployment.

    Args:
        prompt: Text description (supports both English and Chinese)
        negative_prompt: What to avoid in the generation
        output_path: Output MP4 file path
        num_frames: Number of frames (81 = ~5s at 16fps)
        guidance_scale: CFG scale (5.0 recommended for Wan)
        num_inference_steps: Denoising steps
        width: Output video width (must be divisible by 16)
        height: Output video height (must be divisible by 16)
        seed: Random seed for reproducibility
    """
    print("Loading Wan 2.1 1.3B (consumer GPU, 6GB VRAM)...")
    print(f"Prompt: {prompt}")

    pipe = WanPipeline.from_pretrained(
        "Wan-AI/Wan2.1-T2V-1.3B-Diffusers",
        torch_dtype=torch.bfloat16,
    )
    pipe.to("cuda")

    # Enable memory optimizations for consumer GPUs
    pipe.enable_attention_slicing()
    pipe.vae.enable_tiling()

    generator = torch.Generator(device="cuda").manual_seed(seed)

    print(f"Generating {num_frames} frames at {width}x{height}...")
    output = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        height=height,
        width=width,
        num_frames=num_frames,
        guidance_scale=guidance_scale,
        num_inference_steps=num_inference_steps,
        generator=generator,
    )

    export_to_video(output.frames[0], output_path, fps=16)
    print(f"✅ Video saved to: {output_path}")
    return output_path


# ─────────────────────────────────────────────────────────────
# EXAMPLE 2: Wan 2.1 14B — Production Quality Text-to-Video
# ─────────────────────────────────────────────────────────────
def generate_wan_large(
    prompt: str,
    negative_prompt: str = "low quality, blurry, distorted, watermark, text",
    output_path: str = "output_wan_large.mp4",
    num_frames: int = 81,
    guidance_scale: float = 5.0,
    num_inference_steps: int = 50,
    width: int = 1280,
    height: int = 720,
    seed: int = 42,
    use_int8: bool = True,          # Set False for BF16 (requires 40GB)
):
    """
    Generate 1080p video using Wan 2.1 14B — production quality.
    Leads the open-weight leaderboard as of May 2026.

    Args:
        prompt: Text description
        negative_prompt: What to avoid
        output_path: Output MP4 path
        num_frames: Number of frames
        guidance_scale: CFG scale
        num_inference_steps: Denoising steps
        width: Output width (up to 1920 for 1080p)
        height: Output height (up to 1080 for 1080p)
        seed: Random seed
        use_int8: Use INT8 quantization (16GB VRAM) vs BF16 (40GB)
    """
    print(f"Loading Wan 2.1 14B ({'INT8' if use_int8 else 'BF16'})...")
    print(f"Prompt: {prompt}")

    if use_int8:
        # INT8 quantization — requires bitsandbytes
        # pip install bitsandbytes
        from transformers import BitsAndBytesConfig
        quantization_config = BitsAndBytesConfig(load_in_8bit=True)
        pipe = WanPipeline.from_pretrained(
            "Wan-AI/Wan2.1-T2V-14B-Diffusers",
            quantization_config=quantization_config,
            torch_dtype=torch.bfloat16,
        )
    else:
        # Full BF16 — requires 40GB VRAM
        pipe = WanPipeline.from_pretrained(
            "Wan-AI/Wan2.1-T2V-14B-Diffusers",
            torch_dtype=torch.bfloat16,
        )

    pipe.enable_model_cpu_offload()
    pipe.vae.enable_tiling()
    pipe.vae.enable_slicing()

    generator = torch.Generator(device="cuda").manual_seed(seed)

    print(f"Generating {num_frames} frames at {width}x{height} (production quality)...")
    output = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        height=height,
        width=width,
        num_frames=num_frames,
        guidance_scale=guidance_scale,
        num_inference_steps=num_inference_steps,
        generator=generator,
    )

    export_to_video(output.frames[0], output_path, fps=16)
    print(f"✅ Production video saved to: {output_path}")
    return output_path


# ─────────────────────────────────────────────────────────────
# EXAMPLE 3: Wan 2.1 Image-to-Video
# ─────────────────────────────────────────────────────────────
def generate_wan_i2v(
    image_path: str,
    prompt: str,
    negative_prompt: str = "low quality, blurry, distorted",
    output_path: str = "output_wan_i2v.mp4",
    num_frames: int = 81,
    guidance_scale: float = 5.0,
    num_inference_steps: int = 50,
    seed: int = 42,
):
    """
    Animate a static image using Wan 2.1 Image-to-Video.
    The input image becomes the first frame; the model generates motion.

    Args:
        image_path: Path to input image or URL
        prompt: Description of desired motion/animation
        negative_prompt: What to avoid
        output_path: Output MP4 path
        num_frames: Number of frames to generate
        guidance_scale: CFG scale
        num_inference_steps: Denoising steps
        seed: Random seed
    """
    print("Loading Wan 2.1 I2V pipeline...")
    print(f"Image: {image_path}")
    print(f"Motion prompt: {prompt}")

    pipe = WanImageToVideoPipeline.from_pretrained(
        "Wan-AI/Wan2.1-I2V-14B-480P-Diffusers",
        torch_dtype=torch.bfloat16,
    )
    pipe.enable_model_cpu_offload()
    pipe.vae.enable_tiling()

    # Load and preprocess image
    image = load_image(image_path)
    generator = torch.Generator(device="cuda").manual_seed(seed)

    print(f"Animating image into {num_frames} frames...")
    output = pipe(
        image=image,
        prompt=prompt,
        negative_prompt=negative_prompt,
        height=480,
        width=832,
        num_frames=num_frames,
        guidance_scale=guidance_scale,
        num_inference_steps=num_inference_steps,
        generator=generator,
    )

    export_to_video(output.frames[0], output_path, fps=16)
    print(f"✅ I2V video saved to: {output_path}")
    return output_path


# ─────────────────────────────────────────────────────────────
# EXAMPLE 4: Flow Matching — Fewer Steps Demo
# ─────────────────────────────────────────────────────────────
def generate_wan_fast(
    prompt: str,
    output_path: str = "output_wan_fast.mp4",
    seed: int = 42,
):
    """
    Demonstrate Flow Matching efficiency — generate with only 20 steps
    instead of 50, showing the 2.5x speedup with minimal quality loss.

    Wan 2.1 uses Flow Matching (not DDPM), enabling fewer inference steps.
    """
    print("Demonstrating Flow Matching efficiency (20 steps vs 50)...")

    pipe = WanPipeline.from_pretrained(
        "Wan-AI/Wan2.1-T2V-1.3B-Diffusers",
        torch_dtype=torch.bfloat16,
    )
    pipe.to("cuda")
    pipe.enable_attention_slicing()

    generator = torch.Generator(device="cuda").manual_seed(seed)

    # Flow Matching allows high quality at just 20 steps
    print("Generating with 20 steps (Flow Matching efficiency)...")
    output = pipe(
        prompt=prompt,
        negative_prompt="low quality, blurry",
        height=480,
        width=832,
        num_frames=49,
        guidance_scale=5.0,
        num_inference_steps=20,     # Flow Matching: 20 steps ≈ DDPM 100 steps
        generator=generator,
    )

    export_to_video(output.frames[0], output_path, fps=16)
    print(f"✅ Fast generation saved to: {output_path}")
    print("   Note: Flow Matching achieves this quality in 20 steps")
    print("   DDPM would require 50-100 steps for equivalent quality")
    return output_path


# ─────────────────────────────────────────────────────────────
# EXAMPLE 5: VRAM Benchmark Utility
# ─────────────────────────────────────────────────────────────
def check_vram_requirements():
    """
    Check available VRAM and recommend the appropriate Wan 2.1 model.
    """
    if not torch.cuda.is_available():
        print("❌ No CUDA GPU detected. CPU generation is extremely slow.")
        return

    vram_gb = torch.cuda.get_device_properties(0).total_memory / 1e9
    device_name = torch.cuda.get_device_name(0)

    print(f"\n{'='*50}")
    print(f"GPU: {device_name}")
    print(f"VRAM: {vram_gb:.1f} GB")
    print(f"{'='*50}")

    if vram_gb >= 40:
        print("✅ Recommended: Wan 2.1 14B (BF16) — Full quality")
        print("   Model: Wan-AI/Wan2.1-T2V-14B-Diffusers")
        print("   Resolution: Up to 1080p")
    elif vram_gb >= 16:
        print("✅ Recommended: Wan 2.1 14B (INT8) — Production quality")
        print("   Model: Wan-AI/Wan2.1-T2V-14B-Diffusers + INT8 quant")
        print("   Resolution: Up to 720p")
    elif vram_gb >= 12:
        print("✅ Recommended: CogVideoX-5B or Wan 2.1 1.3B")
        print("   Model: THUDM/CogVideoX-5b or Wan-AI/Wan2.1-T2V-1.3B-Diffusers")
        print("   Resolution: Up to 720p")
    elif vram_gb >= 6:
        print("✅ Recommended: Wan 2.1 1.3B — Consumer GPU")
        print("   Model: Wan-AI/Wan2.1-T2V-1.3B-Diffusers")
        print("   Resolution: Up to 480p")
    else:
        print("⚠️  Limited VRAM. Consider:")
        print("   - LTX-Video 2B (most memory efficient)")
        print("   - CPU offloading with pipe.enable_model_cpu_offload()")
        print("   - INT4 quantization (experimental)")


# ─────────────────────────────────────────────────────────────
# MAIN — Demo Execution
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("Video Diffusion Code Examples — Wan 2.1")
    print("Apache 2.0 License | #1 Open-Weight Model (May 2026)")
    print("=" * 60)

    # Check hardware first
    check_vram_requirements()

    print("\nAvailable functions:")
    print("  1. generate_wan_small()   — 1.3B model, 6GB VRAM")
    print("  2. generate_wan_large()   — 14B model, 16-40GB VRAM")
    print("  3. generate_wan_i2v()     — Image-to-Video")
    print("  4. generate_wan_fast()    — Flow Matching speed demo")
    print("  5. check_vram_requirements() — Hardware check")

    print("\nExample prompts (English & Chinese supported):")
    EXAMPLE_PROMPTS = [
        # English
        "A serene Japanese garden with cherry blossoms falling gently, "
        "koi fish swimming in a crystal clear pond, golden hour lighting",

        # Chinese (Wan 2.1 natively supports Chinese prompts)
        "一只雄鹰在雪山之巅翱翔，镜头缓慢推进，史诗级电影画面",

        # Technical/Scientific
        "Microscopic view of neurons firing in slow motion, "
        "bioluminescent blue and purple colors, scientific visualization",

        # Action
        "A Formula 1 car racing through Monaco at night, "
        "motion blur, neon reflections on wet track, cinematic",
    ]

    for i, prompt in enumerate(EXAMPLE_PROMPTS, 1):
        print(f"\n  [{i}] {prompt[:70]}...")

    print("\nQuick start:")
    print('  generate_wan_small(EXAMPLE_PROMPTS[0], "garden.mp4")')
    print('  generate_wan_fast(EXAMPLE_PROMPTS[2], "neurons_fast.mp4")')