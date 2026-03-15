#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Instagram Carousel Generator
Generates Instagram carousel posts from text descriptions using AI.
"""

import os
import sys
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dotenv import load_dotenv
from anthropic import Anthropic
from openai import OpenAI
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import textwrap

# Fix Windows console encoding for emoji support
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv()

# Initialize API clients
anthropic_client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Template configurations
TEMPLATES = {
    "black-minimal": {
        "bg_color": "#000000",
        "text_color": "#FFFFFF",
        "accent_color": "#CCCCCC",
        "font_title_size": 72,
        "font_body_size": 36,
    },
    "black-business": {
        "bg_color": "#1a1a1a",
        "text_color": "#FFFFFF",
        "accent_color": "#FFD700",
        "font_title_size": 68,
        "font_body_size": 34,
    },
    "blue-tech": {
        "bg_color": "#0a1929",
        "text_color": "#FFFFFF",
        "accent_color": "#00d4ff",
        "font_title_size": 70,
        "font_body_size": 36,
    },
}

# Instagram specifications
INSTAGRAM_SIZE = (1080, 1080)


def generate_content_structure(description: str, num_slides: int) -> Dict:
    """
    Use Claude to break down content into slide structure.
    """
    prompt = f"""You are an Instagram content strategist. Create a {num_slides}-slide carousel structure from this description:

"{description}"

Generate a JSON response with this exact structure:
{{
    "slides": [
        {{
            "type": "cover",
            "headline": "Catchy title (max 60 chars)",
            "subtext": "Hook or subtitle (max 100 chars)",
            "visual_prompt": "Brief description for background image"
        }},
        {{
            "type": "content",
            "headline": "Main point headline",
            "body": "Supporting text (max 150 chars)",
            "visual_prompt": "Brief description for background image"
        }},
        ... (more content slides) ...,
        {{
            "type": "cta",
            "headline": "Call to action",
            "body": "Closing statement",
            "visual_prompt": "Brief description for background image"
        }}
    ],
    "caption": "Instagram caption (max 300 chars)",
    "hashtags": ["relevant", "hashtags", "list"]
}}

Rules:
- First slide must be type "cover" (attention-grabbing)
- Middle slides are type "content" (main points)
- Last slide is type "cta" (call-to-action or conclusion)
- Keep text concise and punchy
- Visual prompts should be simple (no text in images)
- Hashtags should be relevant and specific
"""

    response = anthropic_client.messages.create(
        model="claude-opus-4-5-20251101",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )

    # Extract JSON from response
    content = response.content[0].text
    # Find JSON in response (might be wrapped in markdown code blocks)
    if "```json" in content:
        content = content.split("```json")[1].split("```")[0]
    elif "```" in content:
        content = content.split("```")[1].split("```")[0]

    return json.loads(content.strip())


def generate_background_image(visual_prompt: str, retries: int = 3) -> Optional[Image.Image]:
    """
    Generate background image using DALL-E 3.
    """
    for attempt in range(retries):
        try:
            # Enhanced prompt for better backgrounds
            enhanced_prompt = f"""Abstract, minimalist background image: {visual_prompt}.
            Style: clean, professional, blurred, suitable for text overlay.
            No text, no people, no complex details. Soft focus, gradient-friendly."""

            response = openai_client.images.generate(
                model="dall-e-3",
                prompt=enhanced_prompt,
                size="1024x1024",
                quality="standard",
                n=1,
            )

            # Download the image
            image_url = response.data[0].url
            import requests
            from io import BytesIO

            img_response = requests.get(image_url)
            img = Image.open(BytesIO(img_response.content))

            # Resize to Instagram size and apply blur for text readability
            img = img.resize(INSTAGRAM_SIZE, Image.Resampling.LANCZOS)
            img = img.filter(ImageFilter.GaussianBlur(radius=3))

            return img

        except Exception as e:
            print(f"Image generation attempt {attempt + 1} failed: {e}")
            if attempt < retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                print("All image generation attempts failed, using solid color")
                return None

    return None


def create_gradient_background(color1: str, color2: str, size: Tuple[int, int] = INSTAGRAM_SIZE) -> Image.Image:
    """
    Create a gradient background as fallback.
    """
    base = Image.new('RGB', size, color1)
    top = Image.new('RGB', size, color2)
    mask = Image.new('L', size)
    mask_data = []
    for y in range(size[1]):
        for x in range(size[0]):
            mask_data.append(int(255 * (y / size[1])))
    mask.putdata(mask_data)
    base.paste(top, (0, 0), mask)
    return base


def add_text_to_image(
    img: Image.Image,
    headline: str,
    body: Optional[str],
    template: Dict,
    slide_type: str
) -> Image.Image:
    """
    Add text overlay to image with proper formatting.
    """
    draw = ImageDraw.Draw(img)
    width, height = img.size

    # Try to load custom fonts, fallback to default
    try:
        if os.name == 'nt':  # Windows
            font_title = ImageFont.truetype("arialbd.ttf", template["font_title_size"])
            font_body = ImageFont.truetype("arial.ttf", template["font_body_size"])
        else:  # Unix/Mac
            font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", template["font_title_size"])
            font_body = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", template["font_body_size"])
    except:
        font_title = ImageFont.load_default()
        font_body = ImageFont.load_default()

    # Add semi-transparent overlay for better text readability
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    overlay_draw.rectangle([(0, 0), img.size], fill=(0, 0, 0, 128))
    img = img.convert('RGBA')
    img = Image.alpha_composite(img, overlay)
    img = img.convert('RGB')
    draw = ImageDraw.Draw(img)

    # Position text based on slide type
    y_offset = height * 0.3 if slide_type == "cover" else height * 0.25

    # Draw headline
    text_color = template["text_color"]
    accent_color = template.get("accent_color", text_color)

    # Wrap headline
    max_width = width - 120
    wrapped_headline = textwrap.fill(headline, width=25)

    # Calculate text bounding box for centering
    bbox = draw.textbbox((0, 0), wrapped_headline, font=font_title)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x_position = (width - text_width) // 2

    # Draw headline with shadow for better readability
    shadow_offset = 3
    draw.text((x_position + shadow_offset, y_offset + shadow_offset), wrapped_headline, font=font_title, fill="#000000", align="center")
    draw.text((x_position, y_offset), wrapped_headline, font=font_title, fill=text_color, align="center")

    # Draw body text if exists
    if body:
        body_y = y_offset + text_height + 80
        wrapped_body = textwrap.fill(body, width=35)

        bbox_body = draw.textbbox((0, 0), wrapped_body, font=font_body)
        body_width = bbox_body[2] - bbox_body[0]
        x_body = (width - body_width) // 2

        draw.text((x_body + shadow_offset, body_y + shadow_offset), wrapped_body, font=font_body, fill="#000000", align="center")
        draw.text((x_body, body_y), wrapped_body, font=font_body, fill=accent_color, align="center")

    # Add slide number indicator at bottom
    if slide_type != "cover":
        indicator_y = height - 60
        indicator_text = "→ Swipe"
        bbox_indicator = draw.textbbox((0, 0), indicator_text, font=font_body)
        indicator_width = bbox_indicator[2] - bbox_indicator[0]
        x_indicator = (width - indicator_width) // 2
        draw.text((x_indicator, indicator_y), indicator_text, font=font_body, fill=accent_color, align="center")

    return img


def generate_carousel(
    description: str,
    template: str = "black-minimal",
    num_slides: int = 5,
    brand_colors: Optional[Dict] = None,
    skip_images: bool = False
) -> Dict:
    """
    Main function to generate Instagram carousel.

    Args:
        description: Text description of the content
        template: Template name (black-minimal, black-business, blue-tech)
        num_slides: Number of slides to generate (2-10)
        brand_colors: Optional custom colors {"primary": "#hex", "accent": "#hex"}
        skip_images: If True, use gradient backgrounds instead of AI images (faster/cheaper)

    Returns:
        Dict with output_dir, metadata, and status
    """
    print(f"🎨 Generating {num_slides}-slide Instagram carousel...")
    print(f"📝 Description: {description[:100]}...")

    # Validate inputs
    if num_slides < 2 or num_slides > 10:
        raise ValueError("Number of slides must be between 2 and 10")

    if template not in TEMPLATES:
        raise ValueError(f"Template must be one of: {list(TEMPLATES.keys())}")

    # Get template config
    template_config = TEMPLATES[template].copy()
    if brand_colors:
        template_config["text_color"] = brand_colors.get("primary", template_config["text_color"])
        template_config["accent_color"] = brand_colors.get("accent", template_config["accent_color"])

    # Step 1: Generate content structure
    print("🤖 Generating content structure with Claude Opus 4.5...")
    content_data = generate_content_structure(description, num_slides)
    slides = content_data["slides"]

    # Create output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path(f".tmp/instagram_carousel_{timestamp}")
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"📁 Output directory: {output_dir}")

    # Step 2: Generate slides
    generated_slides = []

    for idx, slide in enumerate(slides, 1):
        print(f"🖼️  Generating slide {idx}/{len(slides)}: {slide['type']}")

        # Generate or create background
        if skip_images:
            print("   ⏩ Using gradient background (skip_images=True)")
            bg_img = create_gradient_background(
                template_config["bg_color"],
                "#" + format(int(template_config["bg_color"][1:], 16) + 0x111111, '06x')
            )
        else:
            print(f"   🎨 Generating background image...")
            bg_img = generate_background_image(slide.get("visual_prompt", "abstract background"))

            if bg_img is None:
                print("   ⚠️  Falling back to gradient background")
                bg_img = create_gradient_background(
                    template_config["bg_color"],
                    "#" + format(int(template_config["bg_color"][1:], 16) + 0x111111, '06x')
                )

        # Add text overlay
        print("   ✍️  Adding text overlay...")
        final_img = add_text_to_image(
            bg_img,
            slide["headline"],
            slide.get("body"),
            template_config,
            slide["type"]
        )

        # Save slide
        slide_filename = f"slide_{idx:02d}_{slide['type']}.png"
        slide_path = output_dir / slide_filename
        final_img.save(slide_path, "PNG", quality=95)

        generated_slides.append({
            "number": idx,
            "type": slide["type"],
            "filename": slide_filename,
            "path": str(slide_path)
        })

        print(f"   ✅ Saved: {slide_filename}")

    # Step 3: Save metadata
    metadata = {
        "generated_at": timestamp,
        "description": description,
        "template": template,
        "num_slides": len(slides),
        "slides": generated_slides,
        "caption": content_data.get("caption", ""),
        "hashtags": content_data.get("hashtags", []),
        "instagram_caption": f"{content_data.get('caption', '')}\n\n{' '.join(['#' + tag for tag in content_data.get('hashtags', [])])}"
    }

    metadata_path = output_dir / "metadata.json"
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    print("\n✨ Carousel generation complete!")
    print(f"📍 Location: {output_dir}")
    print(f"📊 Slides: {len(generated_slides)}")
    print(f"\n📱 Instagram Caption:")
    print("-" * 50)
    print(metadata["instagram_caption"])
    print("-" * 50)

    return {
        "status": "success",
        "output_dir": str(output_dir),
        "metadata": metadata,
        "slides": generated_slides
    }


if __name__ == "__main__":
    # Example usage
    import sys

    if len(sys.argv) < 2:
        print("Usage: python generate_instagram_carousel.py <description> [template] [num_slides] [--skip-images]")
        print("\nExample:")
        print('  python generate_instagram_carousel.py "5 tips for better productivity" black-minimal 6')
        sys.exit(1)

    description = sys.argv[1]
    template = sys.argv[2] if len(sys.argv) > 2 else "black-minimal"
    num_slides = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    skip_images = "--skip-images" in sys.argv

    try:
        result = generate_carousel(
            description=description,
            template=template,
            num_slides=num_slides,
            skip_images=skip_images
        )
        print("\n✅ Success!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
