#!/usr/bin/env python3
"""
NexusPoint Discovery & Planning Generator
Pre-configured with NexusPoint business information
Uses Claude Opus 4.5 for superior quality
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from generate_discovery_planning import DiscoveryPlanningGenerator

def main():
    """Generate NexusPoint Discovery & Planning with pre-filled information"""

    print("="*60)
    print("NexusPoint Discovery & Planning Generator")
    print("Powered by Claude Opus 4.5 for Superior Quality")
    print("="*60)
    print()

    # Pre-filled business information
    business_info = {
        'business_name': 'NexusPoint',
        'core_services': '''AI & Automation Systems (Priority 1), Web Development (Priority 2), Digital Marketing (Priority 3).

We build AI systems that replace manual work, increase output, and compound business growth. We deploy:
- n8n automation workflows
- AI agents using ChatGPT APIs
- CRM + email + database automation
- Lead qualification & routing systems
- Internal dashboards & reporting automation
- AI chatbots trained on company data
- Content, ops, and admin task automation

We also build system-aware websites (Webflow, WordPress, React/Next.js) that integrate directly with automations—not just static brochures.

Digital marketing only comes after automation and infrastructure are in place.''',

        'mission': '''We multiply business effort using AI, automation, and smart systems.

Core belief: If a task is repeated, it should be automated. If a decision is delayed, it should be assisted by AI. If a system doesn't scale, it should be redesigned.

Most agencies sell hours. We sell leverage.

Positioning: The automation-first alternative to traditional agencies. We're not selling tools or tactics—we're building systems that compound growth.''',

        'operations': '''Founder-led execution with deep technical capabilities. No junior account managers—clients work directly with technical experts.

We operate on a clear prioritization framework: systems > tactics > tools.

Engagement process:
1. Audit & Diagnosis - Identify bottlenecks, map repetitive workflows, spot automation leverage
2. System Design - Determine what to automate, eliminate, or keep human
3. Implementation - Build AI, automation, and web systems
4. Optimization - Measure, refine, scale

We're opinionated: We won't oversell, overbuild, or waste time. We identify leverage, build systems, make businesses easier to run.''',

        'strategic_direction': '''Position as the automation-first alternative to traditional agencies.

Target: Founders, operators, agencies, SMBs, and startups ready to scale responsibly. Must have decision authority and understand systems thinking.

NOT for: Cheap labor seekers, no decision authority, "just design" requests, anyone allergic to systems thinking.

Differentiation:
- Deep technical execution (AI + full stack)
- Automation-first mindset
- Clear prioritization (systems > tactics > tools)
- Founder-led problem solving (no account manager fluff)

Goal: Own the "leverage" positioning in the agency/automation space. Become the default choice for businesses that understand systems compound faster than hours.''',

        'industry': 'B2B Services / Automation / AI Consulting',

        'target_company_size': 'SMB to Mid-market (5-250 employees)',

        'current_state': 'Need to build new website from scratch that positions us as automation-first, demonstrates technical depth, and attracts clients who value systems over tactics.'
    }

    print("Business Information Loaded:")
    print(f"  - Business: {business_info['business_name']}")
    print(f"  - Services: AI & Automation (Priority 1), Web Dev (Priority 2), Marketing (Priority 3)")
    print(f"  - Positioning: Automation-first, leverage over hours")
    print(f"  - Target: SMB to Mid-market founders and operators")
    print()
    print("Generating high-quality analysis using Claude Opus 4.5...")
    print("This will take 2-3 minutes (multiple deep analysis passes)")
    print()

    # Generate strategy
    generator = DiscoveryPlanningGenerator()
    generator.gather_business_info(business_info)

    try:
        discovery, planning, roadmap = generator.generate_full_document()

        print("\n" + "="*60)
        print("[SUCCESS] NexusPoint Discovery & Planning Complete!")
        print("="*60)
        print("\nYour strategy documents are ready in the .tmp/ directory:")
        print("  - Word Doc (.docx) - Complete strategic analysis")
        print("  - PDF (.pdf) - Executive summary")
        print("\n[LOCATION] .tmp/")
        print("\nWhat's Inside:")
        print("  + Deep business goals analysis (specific to NexusPoint)")
        print("  + Competitive analysis (automation/agency space)")
        print("  + Detailed buyer personas (founders, operators, agencies)")
        print("  + Value proposition & messaging framework")
        print("  + Success metrics & KPIs")
        print("  + Complete sitemap & information architecture")
        print("  + User journey maps (3-5 detailed journeys)")
        print("  + Feature requirements & integrations")
        print("  + Tech stack recommendation with rationale")
        print("  + Wireframes & content requirements")
        print("  + Implementation roadmap")
        print("\nNext Steps:")
        print("  1. Review the complete Discovery & Planning document")
        print("  2. Use separate Content Creation workflow for copywriting")
        print("  3. Share technical specs with development team")
        print("  4. Begin implementation following the roadmap")
        print()

    except Exception as e:
        print(f"\n[ERROR] Generation failed: {e}")
        print("\nPossible issues:")
        print("  1. Check that ANTHROPIC_API_KEY is set in your .env file")
        print("  2. Ensure you have API credits available")
        print("  3. Check internet connection")
        print()


if __name__ == "__main__":
    main()
