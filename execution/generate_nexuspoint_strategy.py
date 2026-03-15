#!/usr/bin/env python3
"""
NexusPoint Website Strategy Generator
Pre-configured with NexusPoint business information
"""

import sys
import os

# Add parent directory to path to import the main generator
sys.path.insert(0, os.path.dirname(__file__))

from generate_website_strategy import WebsiteStrategyGenerator

def main():
    """Generate NexusPoint strategy with pre-filled information"""

    print("=" * 60)
    print("NexusPoint Website Strategy Generator")
    print("=" * 60)
    print()

    # Pre-filled business information
    business_info = {
        'business_name': 'NexusPoint',
        'core_services': 'AI & Automation Systems (Priority 1), Web Development (Priority 2), Digital Marketing (Priority 3). We build AI systems that replace manual work, increase output, and compound business growth through automation-first solutions.',
        'mission': 'We multiply business effort using AI, automation, and smart systems. Most agencies sell hours—we sell leverage. We believe if a task is repeated, it should be automated. If a decision is delayed, it should be assisted by AI. If a system doesn\'t scale, it should be redesigned.',
        'operations': 'We deploy n8n automation workflows, AI agents using ChatGPT APIs, CRM + email + database automation, build system-aware websites (Webflow, WordPress, React/Next.js), and implement digital marketing only after automation and infrastructure are in place. Founder-led execution with deep technical capabilities.',
        'strategic_direction': 'Position as the automation-first alternative to traditional agencies. Target founders, operators, agencies, SMBs, and startups ready to scale responsibly. Focus on clients with decision authority who understand systems thinking. Differentiate through technical depth (AI + full stack), clear prioritization (systems > tactics > tools), and founder-led problem solving over junior account managers.'
    }

    print("Business Information Loaded:")
    print(f"  - Business Name: {business_info['business_name']}")
    print(f"  - Core Services: AI & Automation, Web Development, Digital Marketing")
    print(f"  - Positioning: Automation-first, systems > tactics")
    print()

    # Generate strategy
    generator = WebsiteStrategyGenerator()
    generator.gather_business_info(business_info)

    print("\n" + "=" * 60)
    print("Generating comprehensive website strategy...")
    print("=" * 60 + "\n")

    discovery, planning, content = generator.generate_full_document()

    print("\n" + "=" * 60)
    print("[SUCCESS] NexusPoint Strategy Generation Complete!")
    print("=" * 60)
    print(f"\nYour strategy documents are ready in the .tmp/ directory:")
    print(f"  - Word Doc (.docx) - Full detailed strategy with all copywriting")
    print(f"  - PDF (.pdf) - Executive summary version")
    print(f"\n[LOCATION] .tmp/")
    print("\nWhat's Inside:")
    print("  + Discovery & Strategy (business goals, personas, competitors, value prop, KPIs)")
    print("  + Planning & IA (sitemap, user journeys, features, tech stack)")
    print("  + Full Website Copywriting (homepage, services, about, contact, pricing, FAQ)")
    print("  + Visual Asset Requirements (all image/icon descriptions)")
    print("  + SEO Strategy (keywords, technical requirements)")
    print("  + Brand Voice Guidelines (tone, style, examples)")
    print("\nNext Steps:")
    print("  1. Review the complete strategy document")
    print("  2. Refine copy to match NexusPoint's exact voice")
    print("  3. Share with design/development team")
    print("  4. Begin implementation following the roadmap")
    print()


if __name__ == "__main__":
    main()
