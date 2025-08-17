# -*- coding: utf-8 -*-
import os, time, random
from typing import Optional, Dict, Any

import torch
from diffusers import StableDiffusionPipeline, AutoPipelineForText2Image
BRAND_NAME = os.environ.get('BRAND_NAME','')

MODEL_DEFAULT = os.environ.get("IMG_MODEL_ID", "stabilityai/stable-diffusion-2-1")  # quality
MODEL_FAST    = os.environ.get("IMG_MODEL_FAST", "stabilityai/sd-turbo")            # drafts

PIPE_CACHE: Dict[str, Any] = {}

def _load_pipe(model_id: str):
    global PIPE_CACHE
    if model_id in PIPE_CACHE:
        return PIPE_CACHE[model_id]
    # Prefer AutoPipelineForText2Image for broader model support
    try:
        pipe = AutoPipelineForText2Image.from_pretrained(model_id, torch_dtype=torch.float16, safety_checker=None)
    except Exception:
        pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float16)
    if torch.cuda.is_available():
        pipe = pipe.to("cuda")
        # Memory savers
        try: pipe.enable_attention_slicing()
        except Exception: pass
        try: pipe.enable_vae_slicing()
        except Exception: pass
        try: pipe.enable_xformers_memory_efficient_attention()
        except Exception: pass
    PIPE_CACHE[model_id] = pipe
    return pipe

def generate_image(prompt: str,
                   watermark: bool = True,
                   negative: str = "",
                   steps: int = 25,
                   guidance: float = 7.0,
                   width: int = 512,
                   height: int = 512,
                   seed: Optional[int] = None,
                   fast: bool = False,
                   out_dir: str = "static/images/generated") -> str:
    """
    Devuelve la ruta (relativa a Flask 'static') de la imagen generada.
    """
    model_id = MODEL_FAST if fast else MODEL_DEFAULT
    pipe = _load_pipe(model_id)

    gen = torch.Generator(device="cuda" if torch.cuda.is_available() else "cpu")
    if seed is None:
        seed = random.randint(0, 2**31-1)
    gen = gen.manual_seed(int(seed))

    # sd‑turbo ignora guidance/steps; sd2.1 sí los usa
    kwargs = {}
    if "sd-turbo" not in model_id:
        kwargs.update(dict(num_inference_steps=int(max(1, steps)),
                           guidance_scale=float(guidance)))

    result = pipe(
        prompt,
        negative_prompt=negative or None,
        width=int(width),
        height=int(height),
        generator=gen,
        **kwargs
    )

    img = result.images[0]
    ts = int(time.time()*1000)
    fname = f"img_{ts}_{seed}.png"
    abs_dir = os.path.abspath(out_dir)
    os.makedirs(abs_dir, exist_ok=True)
    fpath = os.path.join(abs_dir, fname)
    
    # Add watermark if enabled
    if watermark and BRAND_NAME:
        from PIL import ImageDraw, ImageFont
        draw = ImageDraw.Draw(img)
        txt = f"{BRAND_NAME}"
        w, h = img.size
        draw.text((w-10, h-20), txt, fill=(255,255,255,128), anchor='rb')
    
    img.save(fpath)
    return fpath  # absolute path; caller can map to url
