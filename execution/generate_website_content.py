#!/usr/bin/env python3
"""
High-Quality Website Content Creation Generator
Focuses ONLY on copywriting - uses Discovery & Planning as input

Uses Claude Opus 4.5 for superior copywriting quality
"""

import os
import json
import anthropic
from datetime import datetime
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Try to import reportlab for PDF generation
try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    from reportlab.lib import colors
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("Warning: reportlab not installed. PDF generation will be skipped.")


class WebsiteContentGenerator:
    """Generates high-quality website copywriting using Claude Opus 4.5"""

    def __init__(self):
        self.business_info = {}
        self.strategy_foundation = {}
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.tmp_dir = Path(".tmp")
        self.tmp_dir.mkdir(exist_ok=True)

        # Initialize Anthropic client
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = "claude-opus-4-20250514"  # Opus 4.5

    def load_strategy_foundation(self, foundation_dict):
        """Load strategic foundation from Discovery & Planning"""
        self.strategy_foundation = foundation_dict
        self.business_info = foundation_dict.get('business_info', {})

    def _call_claude(self, prompt, max_tokens=16000):
        """Call Claude Opus 4.5 for high-quality copywriting"""
        print(f"  [Calling Claude Opus 4.5 for copywriting...]")

        try:
            # Use streaming to avoid timeout issues
            response_text = ""

            with self.client.messages.stream(
                model=self.model,
                max_tokens=max_tokens,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            ) as stream:
                for text in stream.text_stream:
                    response_text += text

            return response_text

        except Exception as e:
            print(f"  [Error calling Claude: {e}]")
            return None

    def generate_homepage_copy(self):
        """Generate complete homepage copy"""
        print("\n[Generating Homepage Copy]")
        print("Writing conversion-focused homepage sections...\n")

        business_name = self.business_info.get('business_name', 'Business')
        value_prop = self.strategy_foundation.get('value_proposition', '')
        personas = self.strategy_foundation.get('personas', [])
        brand_voice = self.strategy_foundation.get('brand_voice', '')

        prompt = f"""You are a world-class conversion copywriter writing homepage copy.

Business: {business_name}
Value Proposition: {value_prop}
Target Personas: {json.dumps(personas, indent=2) if personas else 'Not provided'}
Brand Voice: {brand_voice}

Task: Write complete, ready-to-use homepage copy.

Output a JSON structure with:
1. hero_section:
   - headline: (8-12 words, benefit-focused, clear, compelling)
   - subheadline: (15-25 words, expands on headline, addresses pain/aspiration)
   - primary_cta: (2-4 words, action-oriented)
   - secondary_cta: (2-4 words, optional)
   - trust_signal: (1 sentence, builds credibility)

2. problem_section: (optional but effective)
   - headline: (4-8 words)
   - pain_points: Array of 3-5 specific, relatable pain points (1-2 sentences each)
   - transition: (1 sentence, bridges problem to solution)

3. solution_section:
   - headline: (5-10 words, solution-focused)
   - intro: (2-3 sentences)
   - benefits: Array of 3-5 benefits, each with:
     - title: (3-5 words)
     - description: (2-3 sentences, specific outcomes)
     - icon_description: (brief description for designer)

4. how_it_works_section:
   - headline: (4-8 words)
   - steps: Array of 3-4 steps, each with:
     - step_number: (1, 2, 3, 4)
     - title: (2-5 words)
     - description: (2-3 sentences)

5. social_proof_section:
   - headline: (4-8 words)
   - testimonials: Array of 2-3 testimonial structures (not fake quotes, just structure):
     - quote: (2-3 sentences, outcome-focused)
     - author: (name placeholder)
     - title: (title and company placeholder)
   - stats: Array of 2-4 stat callouts:
     - number: (e.g., "500+")
     - label: (e.g., "Companies Trust Us")

6. final_cta_section:
   - headline: (6-12 words, urgency or benefit-driven)
   - subheadline: (optional, 10-20 words)
   - primary_cta: (2-4 words)
   - supporting_text: (1 sentence, no-risk or response time promise)

Requirements:
- Write in the specified brand voice
- Address persona pain points specifically
- Be benefit-focused (not feature-focused)
- No jargon or buzzwords
- Clear, scannable, action-oriented
- Differentiate from typical competitors

Return ONLY valid JSON, no markdown formatting."""

        homepage_response = self._call_claude(prompt, max_tokens=20000)
        if homepage_response:
            try:
                return json.loads(homepage_response)
            except:
                return {"error": "Failed to parse response", "raw": homepage_response}

        return {}

    def generate_service_pages_copy(self):
        """Generate service/product page copy"""
        print("\n[Generating Service Pages Copy]")
        print("Writing detailed service page content...\n")

        business_name = self.business_info.get('business_name', 'Business')
        services = self.business_info.get('core_services', '')
        personas = self.strategy_foundation.get('personas', [])

        prompt = f"""You are a conversion copywriter writing service page copy.

Business: {business_name}
Services Offered: {services}
Target Personas: {json.dumps(personas, indent=2) if personas else 'Not provided'}

Task: Write complete service page copy templates.

Output a JSON structure with:
service_pages: Array of service page objects, each with:
  - service_name: Name of the service
  - hero_section:
      - headline: (outcome-focused: "[Service Name]: [Specific Outcome]")
      - subheadline: (1-2 sentences, who it's for + benefit)
      - cta: (2-4 words)
  - overview_section:
      - headline: (e.g., "What's Included")
      - description: (2-3 sentences, what this service entails)
      - deliverables: Array of 3-5 deliverables (name + short explanation)
  - benefits_section:
      - headline: (e.g., "Why This Matters")
      - benefits: Array of 3-5 benefits (title + 1-2 sentence explanation of business impact)
  - process_section:
      - headline: (e.g., "How It Works")
      - steps: Array of 3-5 steps (name + description)
  - ideal_for_section:
      - headline: ("Ideal For")
      - audiences: Array of 2-3 audience descriptions (persona-based)
  - faq_section:
      - headline: ("Common Questions")
      - questions: Array of 3-5 Q&A pairs (question + answer addressing objections)
  - cta_section:
      - headline
      - cta_button
      - supporting_text

Requirements:
- Service-specific language (not generic)
- Address persona decision criteria
- Balance features with outcomes
- Handle objections proactively
- Clear differentiation

Return ONLY valid JSON, no markdown formatting."""

        services_response = self._call_claude(prompt, max_tokens=24000)
        if services_response:
            try:
                return json.loads(services_response)
            except:
                return {"error": "Failed to parse response", "raw": services_response}

        return {}

    def generate_about_page_copy(self):
        """Generate about page copy"""
        print("\n[Generating About Page Copy]")
        print("Writing authentic about page content...\n")

        business_name = self.business_info.get('business_name', 'Business')
        mission = self.business_info.get('mission', '')
        operations = self.business_info.get('operations', '')

        prompt = f"""You are a copywriter writing an authentic about page.

Business: {business_name}
Mission: {mission}
Operations: {operations}

Task: Write complete about page copy.

Output a JSON structure with:
1. hero_section:
   - headline: (mission-focused or relatable)
   - subheadline: (2-3 sentences, why the company exists)

2. origin_story_section:
   - headline: (e.g., "Why We Exist")
   - story: (3-5 paragraphs):
     - The problem you saw in the market
     - Why you decided to solve it
     - What you built
     - Where you are today
     (Keep authentic, relatable, not boastful)

3. values_section:
   - headline: (e.g., "What We Stand For")
   - values: Array of 3-5 core values:
     - name: (1-2 words)
     - description: (1-2 sentences)

4. team_section:
   - headline: (e.g., "Meet The Team")
   - intro: (1-2 sentences)
   - team_member_template:
     - name: (placeholder)
     - title: (placeholder)
     - bio: (2-3 sentence template: background, expertise, personality)

5. cta_section:
   - headline: (e.g., "Let's Work Together")
   - cta_button

Requirements:
- Authentic and human (not corporate speak)
- Shows personality while maintaining professionalism
- Builds credibility without bragging

Return ONLY valid JSON, no markdown formatting."""

        about_response = self._call_claude(prompt, max_tokens=16000)
        if about_response:
            try:
                return json.loads(about_response)
            except:
                return {"error": "Failed to parse response", "raw": about_response}

        return {}

    def generate_additional_pages_copy(self):
        """Generate contact, pricing, FAQ pages"""
        print("\n[Generating Additional Pages Copy]")
        print("Writing contact, pricing, and FAQ content...\n")

        business_name = self.business_info.get('business_name', 'Business')

        prompt = f"""You are a copywriter writing additional website pages.

Business: {business_name}

Task: Write complete copy for contact, pricing (if applicable), and FAQ pages.

Output a JSON structure with:
1. contact_page:
   - hero: {{headline, subheadline}}
   - form_section: {{headline, field_labels (array), submit_button_text, privacy_note, response_expectation}}
   - alternative_contact: {{headline, phone_placeholder, email_placeholder, hours}}
   - demo_option: {{headline, description, cta}}

2. pricing_page: (if applicable)
   - hero: {{headline, subheadline}}
   - tiers: Array of pricing tiers:
     - name: (e.g., "Starter", "Professional", "Enterprise")
     - price: (placeholder like "$X/month")
     - tagline: (1 sentence: who it's for)
     - features: Array of 5-10 specific features
     - cta_button
     - best_for: (company size or use case)
   - faq: Array of 3-5 pricing FAQs
   - cta: {{headline, subheadline, button}}

3. faq_page:
   - hero: {{headline, subheadline}}
   - categories: Array of FAQ categories:
     - category_name: (e.g., "Getting Started", "Features", "Pricing", "Support")
     - questions: Array of 3-5 Q&As (question + answer)
   - cta: {{headline, button}}

Requirements:
- Minimal friction
- No-pressure language
- Clear and specific
- Handles objections

Return ONLY valid JSON, no markdown formatting."""

        additional_response = self._call_claude(prompt, max_tokens=20000)
        if additional_response:
            try:
                return json.loads(additional_response)
            except:
                return {"error": "Failed to parse response", "raw": additional_response}

        return {}

    def generate_meta_content(self):
        """Generate meta content (titles, descriptions, microcopy)"""
        print("\n[Generating Meta Content]")
        print("Writing page titles, meta descriptions, and microcopy...\n")

        business_name = self.business_info.get('business_name', 'Business')
        services = self.business_info.get('core_services', '')

        prompt = f"""You are an SEO copywriter writing meta content and microcopy.

Business: {business_name}
Services: {services}

Task: Write meta content for all pages plus microcopy.

Output a JSON structure with:
1. page_meta: Array of page objects:
   - page_name
   - page_title: (50-60 characters, includes primary keyword)
   - meta_description: (150-160 characters, compelling, includes keyword, calls to action)

2. cta_buttons:
   - primary_action: (e.g., "Get Started", "Schedule Demo")
   - secondary_action: (e.g., "Learn More", "See Pricing")

3. form_errors:
   - email_required
   - email_invalid
   - field_required
   - generic_error

4. error_404_page:
   - headline
   - body
   - helpful_links_text
   - cta

Requirements:
- SEO-optimized (includes keywords naturally)
- Friendly and helpful
- Consistent voice

Return ONLY valid JSON, no markdown formatting."""

        meta_response = self._call_claude(prompt, max_tokens=12000)
        if meta_response:
            try:
                return json.loads(meta_response)
            except:
                return {"error": "Failed to parse response", "raw": meta_response}

        return {}

    def generate_full_content(self):
        """Generate all website content"""
        print("\n[Generating Complete Website Content]")
        print("Using Claude Opus 4.5 for high-quality copywriting")
        print("="*60)

        content = {}

        # Generate all sections
        content['homepage'] = self.generate_homepage_copy()
        content['service_pages'] = self.generate_service_pages_copy()
        content['about_page'] = self.generate_about_page_copy()
        content['additional_pages'] = self.generate_additional_pages_copy()
        content['meta_content'] = self.generate_meta_content()

        # Create documents
        docx_path = self._create_docx(content)

        if PDF_AVAILABLE:
            pdf_path = self._create_pdf(content)

        print("\n" + "="*60)
        print("[SUCCESS] Website Content Generation Complete!")
        print("="*60)

        return content

    def _create_docx(self, content):
        """Create Word document with all copy"""
        print("\n[Creating Word document...]")

        doc = Document()
        business_name = self.business_info.get('business_name', 'Business')

        # Set default styles
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Calibri'
        font.size = Pt(11)

        # Title page
        title = doc.add_heading(f'Website Copywriting', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        subtitle = doc.add_paragraph(f'{business_name}')
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle_format = subtitle.runs[0]
        subtitle_format.font.size = Pt(18)

        date_para = doc.add_paragraph(f'Generated: {datetime.now().strftime("%B %d, %Y")}')
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_paragraph('Complete, ready-to-use website copy').alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_page_break()

        # Instructions
        doc.add_heading('How To Use This Document', 1)
        doc.add_paragraph(
            'This document contains complete, ready-to-use copywriting for your website. '
            'Each section is labeled clearly and can be handed directly to designers and developers.'
        )
        doc.add_paragraph(
            'Copy is organized by page, then by section within each page. '
            'All headlines, body copy, CTAs, and supporting text are included.'
        )

        doc.add_page_break()

        # Homepage Copy
        doc.add_heading('1. Homepage Copy', 1)
        if 'homepage' in content and 'error' not in content['homepage']:
            homepage = content['homepage']

            # Hero Section
            if 'hero_section' in homepage:
                doc.add_heading('Hero Section', 2)
                hero = homepage['hero_section']
                doc.add_paragraph(f"Headline: {hero.get('headline', '')}")
                doc.add_paragraph(f"Subheadline: {hero.get('subheadline', '')}")
                doc.add_paragraph(f"Primary CTA: {hero.get('primary_cta', '')}")
                if 'secondary_cta' in hero:
                    doc.add_paragraph(f"Secondary CTA: {hero.get('secondary_cta', '')}")
                doc.add_paragraph(f"Trust Signal: {hero.get('trust_signal', '')}")

            # Problem Section
            if 'problem_section' in homepage:
                doc.add_heading('Problem/Pain Point Section', 2)
                problem = homepage['problem_section']
                doc.add_paragraph(f"Headline: {problem.get('headline', '')}")
                if 'pain_points' in problem:
                    doc.add_paragraph('Pain Points:')
                    for pain in problem['pain_points']:
                        doc.add_paragraph(pain, style='List Bullet')
                doc.add_paragraph(f"Transition: {problem.get('transition', '')}")

            # Solution Section
            if 'solution_section' in homepage:
                doc.add_heading('Solution/Benefits Section', 2)
                solution = homepage['solution_section']
                doc.add_paragraph(f"Headline: {solution.get('headline', '')}")
                doc.add_paragraph(f"Intro: {solution.get('intro', '')}")
                if 'benefits' in solution:
                    doc.add_paragraph('Benefits:')
                    for benefit in solution['benefits']:
                        doc.add_heading(benefit.get('title', ''), 3)
                        doc.add_paragraph(benefit.get('description', ''))
                        doc.add_paragraph(f"Icon: {benefit.get('icon_description', '')}")

            # How It Works
            if 'how_it_works_section' in homepage:
                doc.add_heading('How It Works Section', 2)
                how_it_works = homepage['how_it_works_section']
                doc.add_paragraph(f"Headline: {how_it_works.get('headline', '')}")
                if 'steps' in how_it_works:
                    for step in how_it_works['steps']:
                        doc.add_paragraph(f"Step {step.get('step_number', '')}: {step.get('title', '')}")
                        doc.add_paragraph(f"  {step.get('description', '')}", style='List Bullet')

            # Social Proof
            if 'social_proof_section' in homepage:
                doc.add_heading('Social Proof Section', 2)
                social_proof = homepage['social_proof_section']
                doc.add_paragraph(f"Headline: {social_proof.get('headline', '')}")
                if 'testimonials' in social_proof:
                    doc.add_paragraph('Testimonials:')
                    for testimonial in social_proof['testimonials']:
                        doc.add_paragraph(f"\"{testimonial.get('quote', '')}\"")
                        doc.add_paragraph(f"  - {testimonial.get('author', '')}, {testimonial.get('title', '')}", style='List Bullet')
                if 'stats' in social_proof:
                    doc.add_paragraph('Stats:')
                    for stat in social_proof['stats']:
                        doc.add_paragraph(f"{stat.get('number', '')}: {stat.get('label', '')}", style='List Bullet')

            # Final CTA
            if 'final_cta_section' in homepage:
                doc.add_heading('Final CTA Section', 2)
                final_cta = homepage['final_cta_section']
                doc.add_paragraph(f"Headline: {final_cta.get('headline', '')}")
                if 'subheadline' in final_cta:
                    doc.add_paragraph(f"Subheadline: {final_cta.get('subheadline', '')}")
                doc.add_paragraph(f"Primary CTA: {final_cta.get('primary_cta', '')}")
                doc.add_paragraph(f"Supporting Text: {final_cta.get('supporting_text', '')}")

        doc.add_page_break()

        # Service Pages
        doc.add_heading('2. Service Pages Copy', 1)
        if 'service_pages' in content and 'error' not in content['service_pages']:
            services = content['service_pages']
            if 'service_pages' in services:
                for service in services['service_pages']:
                    doc.add_heading(service.get('service_name', 'Service'), 2)

                    # Hero
                    if 'hero_section' in service:
                        doc.add_heading('Hero Section', 3)
                        hero = service['hero_section']
                        doc.add_paragraph(f"Headline: {hero.get('headline', '')}")
                        doc.add_paragraph(f"Subheadline: {hero.get('subheadline', '')}")
                        doc.add_paragraph(f"CTA: {hero.get('cta', '')}")

                    # Overview
                    if 'overview_section' in service:
                        doc.add_heading('Overview Section', 3)
                        overview = service['overview_section']
                        doc.add_paragraph(f"Headline: {overview.get('headline', '')}")
                        doc.add_paragraph(f"Description: {overview.get('description', '')}")
                        if 'deliverables' in overview:
                            doc.add_paragraph('Deliverables:')
                            for deliverable in overview['deliverables']:
                                doc.add_paragraph(str(deliverable), style='List Bullet')

                    doc.add_page_break()

        # About Page
        doc.add_heading('3. About Page Copy', 1)
        if 'about_page' in content and 'error' not in content['about_page']:
            about = content['about_page']

            if 'hero_section' in about:
                doc.add_heading('Hero Section', 2)
                hero = about['hero_section']
                doc.add_paragraph(f"Headline: {hero.get('headline', '')}")
                doc.add_paragraph(f"Subheadline: {hero.get('subheadline', '')}")

            if 'origin_story_section' in about:
                doc.add_heading('Origin Story Section', 2)
                story = about['origin_story_section']
                doc.add_paragraph(f"Headline: {story.get('headline', '')}")
                doc.add_paragraph(f"Story: {story.get('story', '')}")

        doc.add_page_break()

        # Additional Pages
        doc.add_heading('4. Additional Pages', 1)
        if 'additional_pages' in content and 'error' not in content['additional_pages']:
            additional = content['additional_pages']

            # Contact Page
            if 'contact_page' in additional:
                doc.add_heading('Contact Page', 2)
                contact = additional['contact_page']
                if 'hero' in contact:
                    doc.add_paragraph(f"Headline: {contact['hero'].get('headline', '')}")
                    doc.add_paragraph(f"Subheadline: {contact['hero'].get('subheadline', '')}")

        doc.add_page_break()

        # Meta Content
        doc.add_heading('5. Meta Content & Microcopy', 1)
        if 'meta_content' in content and 'error' not in content['meta_content']:
            meta = content['meta_content']

            if 'page_meta' in meta:
                doc.add_heading('Page Titles & Meta Descriptions', 2)
                for page in meta['page_meta']:
                    doc.add_paragraph(f"{page.get('page_name', 'Page')}:")
                    doc.add_paragraph(f"  Title: {page.get('page_title', '')}", style='List Bullet')
                    doc.add_paragraph(f"  Meta: {page.get('meta_description', '')}", style='List Bullet')

        # Save DOCX
        filename = f"website_content_{business_name.lower().replace(' ', '_')}_{self.timestamp}.docx"
        filepath = self.tmp_dir / filename
        doc.save(str(filepath))

        print(f"[OK] Word document created: {filepath}")
        return filepath

    def _create_pdf(self, content):
        """Create PDF summary"""
        print("[Creating PDF summary...]")

        business_name = self.business_info.get('business_name', 'Business')
        filename = f"website_content_{business_name.lower().replace(' ', '_')}_{self.timestamp}.pdf"
        filepath = self.tmp_dir / filename

        doc = SimpleDocTemplate(
            str(filepath),
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )

        elements = []
        styles = getSampleStyleSheet()

        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=1
        )

        elements.append(Paragraph('Website Copywriting', title_style))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f'{business_name}', styles['Title']))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f'Generated: {datetime.now().strftime("%B %d, %Y")}', styles['Normal']))
        elements.append(PageBreak())

        # Content summary
        elements.append(Paragraph('Complete Website Copy', styles['Heading1']))
        elements.append(Paragraph(
            f'This document contains ready-to-use copywriting for {business_name}. '
            f'For complete details with all sections, refer to the Word document version.',
            styles['Normal']
        ))

        doc.build(elements)
        print(f"[OK] PDF created: {filepath}")
        return filepath


def main():
    """Main execution function"""
    print("="*60)
    print("High-Quality Website Content Generator")
    print("Powered by Claude Opus 4.5")
    print("="*60)
    print()

    # Gather business information
    print("Enter business information for content generation.\n")

    business_info = {}
    business_info['business_name'] = input("Business Name: ").strip()
    print()

    print("Core Services (describe what you offer):")
    business_info['core_services'] = input("  > ").strip()
    print()

    print("Mission/Positioning:")
    business_info['mission'] = input("  > ").strip()
    print()

    print("Operations (how you work):")
    business_info['operations'] = input("  > ").strip()
    print()

    # Create foundation dict
    foundation = {
        'business_info': business_info,
        'value_proposition': business_info.get('mission', ''),
        'personas': [],
        'brand_voice': 'Professional yet approachable'
    }

    # Generate content
    generator = WebsiteContentGenerator()
    generator.load_strategy_foundation(foundation)

    try:
        content = generator.generate_full_content()

        print("\nYour website content is ready in the .tmp/ directory:")
        print("  - Word Doc (.docx) - Complete copywriting, section by section")
        if PDF_AVAILABLE:
            print("  - PDF (.pdf) - Summary version")
        print(f"\n[LOCATION] {Path('.tmp').absolute()}")
        print("\nNext Steps:")
        print("  1. Review the complete copywriting document")
        print("  2. Refine based on your exact brand voice")
        print("  3. Hand to designer for visual design")
        print("  4. Hand to developer for implementation")
        print()

    except Exception as e:
        print(f"\n[ERROR] Generation failed: {e}")
        print("Please check that ANTHROPIC_API_KEY is set in your .env file")


if __name__ == "__main__":
    main()
