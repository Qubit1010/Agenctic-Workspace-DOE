# Instagram Carousel Generator - Quick Start Guide

## Overview
Generate professional Instagram carousel posts from text descriptions using AI. The system uses Claude Opus 4.5 for content planning and DALL-E 3 for background images.

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Keys
Add to your `.env` file:
```bash
ANTHROPIC_API_KEY=your_anthropic_key_here
OPENAI_API_KEY=your_openai_key_here
```

## Usage

### Basic Usage (Command Line)
```bash
python execution/generate_instagram_carousel.py "Your content description here" black-minimal 5
```

### Arguments
1. **Description** (required): Text description of your content
2. **Template** (optional, default: black-minimal):
   - `black-minimal` - Clean black background, white text
   - `black-business` - Professional with gold accents
   - `blue-tech` - Modern blue gradient
3. **Number of slides** (optional, default: 5): 2-10 slides
4. **--skip-images** (optional): Use gradients instead of AI images (faster, cheaper)

### Examples

#### Example 1: Productivity Tips
```bash
python execution/generate_instagram_carousel.py "5 productivity hacks for entrepreneurs: time blocking, eliminate distractions, batch similar tasks, take breaks, use the 2-minute rule" black-business 6
```

#### Example 2: Mental Health
```bash
python execution/generate_instagram_carousel.py "Ways to improve mental health: daily meditation, exercise, quality sleep, social connections, therapy" black-minimal 6
```

#### Example 3: Tech Tips (Fast Mode)
```bash
python execution/generate_instagram_carousel.py "Top Python libraries for data science: pandas, numpy, scikit-learn, matplotlib" blue-tech 5 --skip-images
```

### Python Script Usage
```python
from execution.generate_instagram_carousel import generate_carousel

# Generate carousel
result = generate_carousel(
    description="Your content here",
    template="black-minimal",
    num_slides=5,
    brand_colors={"primary": "#000000", "accent": "#FFD700"},  # Optional
    skip_images=False  # Set True for faster generation
)

# Access results
print(f"Output directory: {result['output_dir']}")
print(f"Caption: {result['metadata']['instagram_caption']}")
print(f"Generated {len(result['slides'])} slides")
```

## Available Templates

### Black Minimal
- Background: Pure black
- Text: White
- Accent: Light gray
- Style: Clean, minimalist, timeless

### Black Business
- Background: Dark charcoal
- Text: White
- Accent: Gold
- Style: Professional, premium, corporate

### Blue Tech
- Background: Dark navy blue
- Text: White
- Accent: Cyan
- Style: Modern, tech-forward, energetic

## Custom Branding
```python
generate_carousel(
    description="Your content",
    template="black-minimal",
    brand_colors={
        "primary": "#FF6B6B",  # Your brand color
        "accent": "#4ECDC4"    # Your accent color
    }
)
```

## Output Structure

After generation, you'll find:

```
.tmp/instagram_carousel_20260103_220530/
├── slide_01_cover.png          # Cover slide (hook)
├── slide_02_content.png        # Content slide 1
├── slide_03_content.png        # Content slide 2
├── slide_04_content.png        # Content slide 3
├── slide_05_cta.png           # Call-to-action slide
└── metadata.json              # Caption, hashtags, details
```

### Metadata JSON
```json
{
  "generated_at": "20260103_220530",
  "description": "Original input",
  "template": "black-minimal",
  "num_slides": 5,
  "slides": [...],
  "caption": "Instagram caption text",
  "hashtags": ["relevant", "hashtags"],
  "instagram_caption": "Caption with hashtags ready to paste"
}
```

## Tips for Best Results

### Content Description
- **Be specific**: Include key points you want to cover
- **Structure**: List main ideas clearly
- **Length**: 2-3 sentences minimum for good content generation

### Template Selection
- **Black Minimal**: Educational, inspirational, quotes
- **Black Business**: Professional tips, business advice
- **Blue Tech**: Technology, science, innovation

### Number of Slides
- **3-5 slides**: Quick tips, simple concepts
- **6-8 slides**: Detailed guides, step-by-step
- **9-10 slides**: Comprehensive tutorials, stories

## Performance & Costs

### Generation Time
- **With AI images**: ~45-60 seconds for 5 slides
- **Skip images mode**: ~10-15 seconds for 5 slides

### API Costs (Estimated)
- **Claude Opus 4.5**: ~$0.01-0.02 per carousel
- **DALL-E 3**: ~$0.04 per image × num_slides
- **Total**: ~$0.20-0.30 per 5-slide carousel

### Fast Mode (--skip-images)
- **Cost**: ~$0.01-0.02 (Claude only)
- **Use for**: Testing, high-volume, budget-friendly

## Troubleshooting

### "No API key found"
- Check `.env` file exists
- Verify `ANTHROPIC_API_KEY` and `OPENAI_API_KEY` are set
- Restart terminal after adding keys

### "Image generation failed"
- Check OpenAI API credits
- Use `--skip-images` flag as workaround
- System automatically falls back to gradients

### "Text doesn't fit"
- Reduce description length
- Use fewer slides for complex topics
- Text auto-wraps and truncates if needed

### Font errors (Windows/Mac)
- System uses fallback fonts automatically
- No action needed

## Advanced: Webhook Integration

To add webhook support for automated generation:

```bash
# See directives/add_webhook.md for full instructions
# This would allow triggering carousel generation via HTTP POST
```

## Next Steps

1. **Test it**: Run with sample content
2. **Customize**: Adjust colors and templates
3. **Batch generate**: Create multiple carousels
4. **Upload**: Post directly to Instagram
5. **Iterate**: Update directive with learnings

## Support

For issues or improvements:
1. Check [directives/generate_instagram_carousel.md](directives/generate_instagram_carousel.md)
2. Update directive with learnings
3. Self-anneal the system

---

**DOE Framework**: This follows the 3-layer architecture
- **Directive**: [directives/generate_instagram_carousel.md](directives/generate_instagram_carousel.md)
- **Orchestration**: You (Claude) route decisions
- **Execution**: [execution/generate_instagram_carousel.py](execution/generate_instagram_carousel.py)
