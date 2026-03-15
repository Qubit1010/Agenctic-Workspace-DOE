# Generate Instagram Carousel Post

## Purpose
Generate Instagram carousel posts from text descriptions using AI to create engaging visual content with text overlays. The system uses Canva-style templates and generates multiple slides for carousel posts.

## Inputs
1. **Text description**: Natural language description of the content/topic
2. **Template style**: Choice of template (black-minimal, black-business, blue-tech, or custom)
3. **Number of slides**: How many slides to generate (2-10, default: 5)
4. **Brand colors** (optional): Custom color scheme
5. **Output format**: PNG images (Instagram-ready: 1080x1080px)

## Process Flow

### Step 1: Content Generation
- Use Claude API (Opus 4.5) to analyze the text description
- Break down content into slide-worthy chunks
- Generate:
  - Cover slide with hook/title
  - Content slides (main points)
  - CTA/conclusion slide
- Ensure each slide has:
  - Main headline (max 60 characters)
  - Supporting text (max 150 characters)
  - Visual suggestion

### Step 2: Image Generation
- Use DALL-E 3 or Stable Diffusion for background images
- Generate relevant background for each slide based on content
- Apply template styling (text overlays, colors, layouts)
- Use PIL/Pillow for text rendering and composition

### Step 3: Template Application
Templates available:
- **black-minimal**: Black background, white text, minimal design
- **black-business**: Professional black theme with gold accents
- **blue-tech**: Modern blue gradient with tech vibe
- **custom**: User-defined colors and style

### Step 4: Output
- Save each slide as PNG (1080x1080px)
- Store in `.tmp/instagram_carousel_[timestamp]/`
- Generate metadata JSON with captions and hashtags
- Optional: Upload to Google Drive or specified location

## Tools/Scripts
- **Execution script**: `execution/generate_instagram_carousel.py`
- **Required packages**:
  - `anthropic` (Claude API)
  - `openai` (DALL-E)
  - `Pillow` (Image processing)
  - `python-dotenv` (Environment variables)

## Environment Variables Required
```
ANTHROPIC_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
```

## Output Structure
```
.tmp/instagram_carousel_[timestamp]/
├── slide_01_cover.png
├── slide_02_content.png
├── slide_03_content.png
├── ...
├── slide_N_cta.png
└── metadata.json
```

## Edge Cases & Considerations

### Content Issues
- **Too little content**: Generate minimum 3 slides (cover, 1 content, CTA)
- **Too much content**: Split into multiple carousels or truncate
- **Inappropriate content**: Use Claude's content filtering

### Image Generation
- **API failures**: Retry with exponential backoff (max 3 attempts)
- **Rate limits**: Queue requests with delays
- **Poor quality**: Regenerate with refined prompts

### Template Issues
- **Text overflow**: Auto-resize font or truncate with ellipsis
- **Color contrast**: Ensure WCAG AA compliance for readability
- **Font availability**: Fallback to system fonts if custom unavailable

### Performance
- **Average generation time**: 30-60 seconds for 5-slide carousel
- **Cost estimate**: ~$0.15-0.30 per carousel (API costs)
- **Batch processing**: Support multiple carousels in sequence

## Success Criteria
- All slides generated at correct resolution (1080x1080px)
- Text is readable with good contrast
- Images are relevant to content
- Metadata includes suggested caption and hashtags
- Files saved in correct location

## Example Usage
```python
from execution.generate_instagram_carousel import generate_carousel

result = generate_carousel(
    description="5 tips for better sleep: consistent schedule, dark room, no screens before bed, cool temperature, relaxation routine",
    template="black-minimal",
    num_slides=6,
    brand_colors={"primary": "#000000", "accent": "#FFFFFF"}
)

print(f"Carousel generated: {result['output_dir']}")
print(f"Caption: {result['metadata']['caption']}")
```

## Improvements & Learnings
- **2026-01-03**: Initial directive created
- Add learnings here as the system is used and refined
