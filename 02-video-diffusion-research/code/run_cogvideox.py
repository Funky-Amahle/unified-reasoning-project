"""
ResearchMind Video Diffusion — Runnable Code Examples
CogVideoX + Wan 2.1 via Hugging Face Diffusers
============================================================
Requirements:
    pip install diffusers transformers accelerate torch torchvision
    pip install imageio imageio-ffmpeg sentencepiece

Hardware:
    CogVideoX-5B: ~12GB VRAM (BF16), ~24GB recommended
    Wan 2.1 1.3B:  ~6GB VRAM (BF16), consumer GPU viable
    Wan 2.1 14B:  ~16GB VRAM (INT8), ~40GB recommended (BF16)
"""

# ─────────────────────────────────────────────────────────────
# EXAMPLE 1: CogVideoX-5B — Text-to-Video Generation
# ─────────────────────────────────────────────────────────────
"""
CogVideoX-5B by Zhipu AI
- 5B parameters, ~12GB VRAM (BF16)
- 6-second video at 720x480 resolution
- Apache 2.0 compatible license
- Supports text-to-video and image-to-video
"""

import torch
from diffusers import CogVideoXPipeline
from diffusers.utils import export_to_video

def generate_cogvideox(
    prompt: str,
    output_path: str = "output_cogvideox.mp4",
    num_frames: int = 49,          # ~6 seconds at 8fps
    guidance_scale: float = 6.0,
    num_inference_steps: int = 50,
    seed: int = 42,
):
    """
    Generate a video using CogVideoX-5B.

    Args:
        prompt: Text description of the video to generate
        output_path: Path to save the output MP4 file
        num_frames: Number of frames (49 = ~6s at 8fps)
        guidance_scale: CFG scale (higher = more prompt adherence)
        num_inference_steps: Denoising steps (50 = good quality)
        seed: Random seed for reproducibility

    Returns:
        Path to the generated video file
    """
    print(f"Loading CogVideoX-5B pipeline...")
    print(f"Prompt: {prompt}")

    # Load pipeline with BF16 for memory efficiency
    pipe = CogVideoXPipeline.from_pretrained(
        "THUDM/CogVideoX-5b",
        torch_dtype=torch.bfloat16,
    )

    # Memory optimizations
    pipe.enable_model_cpu_offload()          # Offload to CPU when not in use
    pipe.vae.enable_tiling()                 # Tile VAE for lower VRAM
    pipe.vae.enable_slicing()               # Slice VAE for lower VRAM

    # Generate video
    generator = torch.Generator(device="cuda").manual_seed(seed)

    print(f"Generating {num_frames} frames ({num_inference_steps} steps)...")
    video = pipe(
        prompt=prompt,
        num_videos_per_prompt=1,
        num_inference_steps=num_inference_steps,
        num_frames=num_frames,
        guidance_scale=guidance_scale,
        generator=generator,
    ).frames[0]

    # Export to MP4
    export_to_video(video, output_path, fps=8)
    print(f"✅ Video saved to: {output_path}")
    return output_path


# ─────────────────────────────────────────────────────────────
# EXAMPLE 2: CogVideoX-1.5-5B — Longer Duration (10 seconds)
# ─────────────────────────────────────────────────────────────
def generate_cogvideox_long(
    prompt: str,
    output_path: str = "output_cogvideox_long.mp4",
    seed: int = 42,
):
    """
    Generate a 10-second video using CogVideoX-1.5-5B.
    Supports 1360x768 resolution — highest resolution open-weight model.

    Args:
        prompt: Text description of the video
        output_path: Output MP4 path
        seed: Random seed
    """
    print("Loading CogVideoX-1.5-5B (10s, 1360x768)...")

    pipe = CogVideoXPipeline.from_pretrained(
        "THUDM/CogVideoX1.5-5B",
        torch_dtype=torch.bfloat16,
    )
    pipe.enable_model_cpu_offload()
    pipe.vae.enable_tiling()
    pipe.vae.enable_slicing()

    generator = torch.Generator(device="cuda").manual_seed(seed)

    print("Generating 10-second video...")
    video = pipe(
        prompt=prompt,
        num_videos_per_prompt=1,
        num_inference_steps=50,
        num_frames=81,              # ~10 seconds at 8fps
        guidance_scale=6.0,
        width=1360,
        height=768,
        generator=generator,
    ).frames[0]

    export_to_video(video, output_path, fps=8)
    print(f"✅ Long video saved to: {output_path}")
    return output_path


# ─────────────────────────────────────────────────────────────
# EXAMPLE 3: CogVideoX Image-to-Video
# ─────────────────────────────────────────────────────────────
def generate_cogvideox_i2v(
    image_path: str,
    prompt: str,
    output_path: str = "output_i2v.mp4",
    seed: int = 42,
):
    """
    Animate a static image into a video using CogVideoX-5B-I2V.

    Args:
        image_path: Path to input image (will be used as first frame)
        prompt: Text description of desired motion/animation
        output_path: Output MP4 path
        seed: Random seed
    """
    from diffusers import CogVideoXImageToVideoPipeline
    from diffusers.utils import load_image

    print("Loading CogVideoX-5B-I2V (Image-to-Video)...")

    pipe = CogVideoXImageToVideoPipeline.from_pretrained(
        "THUDM/CogVideoX-5b-I2V",
        torch_dtype=torch.bfloat16,
    )
    pipe.enable_model_cpu_offload()
    pipe.vae.enable_tiling()
    pipe.vae.enable_slicing()

    image = load_image(image_path)
    generator = torch.Generator(device="cuda").manual_seed(seed)

    print(f"Animating image: {image_path}")
    video = pipe(
        prompt=prompt,
        image=image,
        num_videos_per_prompt=1,
        num_inference_steps=50,
        num_frames=49,
        guidance_scale=6.0,
        generator=generator,
    ).frames[0]

    export_to_video(video, output_path, fps=8)
    print(f"✅ I2V video saved to: {output_path}")
    return output_path


# ─────────────────────────────────────────────────────────────
# EXAMPLE 4: Batch Generation with Multiple Prompts
# ─────────────────────────────────────────────────────────────
def batch_generate(
    prompts: list,
    output_dir: str = "batch_outputs/",
    model_id: str = "THUDM/CogVideoX-5b",
):
    """
    Generate multiple videos from a list of prompts efficiently
    by loading the model once and reusing it.

    Args:
        prompts: List of text prompts
        output_dir: Directory to save output videos
        model_id: HuggingFace model ID
    """
    import os
    os.makedirs(output_dir, exist_ok=True)

    print(f"Loading {model_id} for batch generation...")
    pipe = CogVideoXPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.bfloat16,
    )
    pipe.enable_model_cpu_offload()
    pipe.vae.enable_tiling()
    pipe.vae.enable_slicing()

    results = []
    for i, prompt in enumerate(prompts):
        output_path = os.path.join(output_dir, f"video_{i:03d}.mp4")
        print(f"\n[{i+1}/{len(prompts)}] Generating: {prompt[:60]}...")

        video = pipe(
            prompt=prompt,
            num_videos_per_prompt=1,
            num_inference_steps=50,
            num_frames=49,
            guidance_scale=6.0,
            generator=torch.Generator(device="cuda").manual_seed(i),
        ).frames[0]

        export_to_video(video, output_path, fps=8)
        results.append(output_path)
        print(f"  ✅ Saved: {output_path}")

    print(f"\n✅ Batch complete: {len(results)} videos generated")
    return results


# ─────────────────────────────────────────────────────────────
# MAIN — Demo Execution
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Example prompts showcasing different video types
    DEMO_PROMPTS = [
        # Cinematic nature
        "A majestic eagle soaring over snow-capped mountain peaks at golden hour, "
        "cinematic 4K footage, dramatic lighting, slow motion",

        # Abstract/artistic
        "Colorful paint droplets falling in slow motion into clear water, "
        "macro photography, vibrant colors, artistic",

        # Urban/architectural
        "Time-lapse of a futuristic city skyline at night with flying vehicles, "
        "neon lights reflecting on wet streets, cyberpunk aesthetic",

        # Scientific visualization
        "A DNA double helix slowly rotating in a blue bioluminescent environment, "
        "scientific visualization, molecular detail",
    ]

    print("=" * 60)
    print("Video Diffusion Code Examples — CogVideoX")
    print("=" * 60)
    print("\nAvailable functions:")
    print("  1. generate_cogvideox()       — 6s T2V (5B model)")
    print("  2. generate_cogvideox_long()  — 10s T2V (1.5-5B model)")
    print("  3. generate_cogvideox_i2v()   — Image-to-Video")
    print("  4. batch_generate()           — Multiple prompts")
    print("\nExample usage:")
    print('  generate_cogvideox(DEMO_PROMPTS[0], "eagle_flight.mp4")')
    print("\nNote: Requires CUDA GPU with 12GB+ VRAM for 5B model")
    print("      Use CogVideoX-2B for lower VRAM requirements")