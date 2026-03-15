#!/usr/bin/env python3
"""
NexusPoint Website Content Generator
Pre-configured with NexusPoint information from Discovery & Planning
Uses Claude Opus 4.5 for superior copywriting quality
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from generate_website_content import WebsiteContentGenerator

def main():
    """Generate NexusPoint website content"""

    print("="*60)
    print("NexusPoint Website Content Generator")
    print("Powered by Claude Opus 4.5 for Superior Copywriting")
    print("="*60)
    print()

    # Pre-filled business information and strategic foundation
    business_info = {
        'business_name': 'NexusPoint',
        'core_services': '''AI & Automation Systems (Priority 1), Web Development (Priority 2), Digital Marketing (Priority 3).

Priority 1: AI & Automation Systems
- n8n automation workflows
- AI agents using ChatGPT APIs
- CRM + email + database automation
- Lead qualification & routing systems
- Internal dashboards & reporting automation
- AI chatbots trained on company data
- Content, ops, and admin task automation

Priority 2: Web Development
- System-aware websites (Webflow, WordPress, React/Next.js)
- Not just static brochures—websites that integrate with automations
- Client portals & dashboards
- Conversion-optimized landing pages

Priority 3: Digital Marketing
- Only after automation and infrastructure are in place
- SEO-focused website redesigns
- Funnel optimization
- Marketing systems that don't require daily babysitting''',

        'mission': '''We multiply business effort using AI, automation, and smart systems.

Core Beliefs:
- If a task is repeated, it should be automated
- If a decision is delayed, it should be assisted by AI
- If a system doesn't scale, it should be redesigned

Positioning: Most agencies sell hours. We sell leverage.

We're the automation-first alternative to traditional agencies. We don't sell tools or tactics—we build systems that compound growth.''',

        'operations': '''Founder-led execution with deep technical capabilities. No junior account managers—clients work directly with technical experts.

Priority Framework: systems > tactics > tools

Engagement Process:
1. Audit & Diagnosis - Identify bottlenecks, map repetitive workflows, spot automation leverage
2. System Design - Determine what to automate, eliminate, or keep human
3. Implementation - Build AI, automation, and web systems
4. Optimization - Measure, refine, scale

We're opinionated: We won't oversell, overbuild, or waste time. We identify leverage, build systems, make businesses easier to run.''',

        'strategic_direction': '''Target: Founders, operators, agencies, SMBs, and startups ready to scale responsibly (5-250 employees). Must have decision authority and understand systems thinking.

NOT for: Cheap labor seekers, no decision authority, "just design" requests, anyone allergic to systems thinking.

Differentiation:
- Deep technical execution (AI + full stack)
- Automation-first mindset (not just web design)
- Clear prioritization (systems > tactics > tools)
- Founder-led problem solving (no account manager fluff)
- Leverage over hours

Goal: Own the "leverage" positioning in the agency/automation space. Become the default choice for businesses that understand systems compound faster than hours.'''
    }

    # Strategic foundation from Discovery & Planning
    foundation = {
        'business_info': business_info,

        'value_proposition': 'The automation-first agency that multiplies business effort using AI and smart systems. Most agencies sell hours. We sell leverage.',

        'personas': [
            {
                'name': 'Operations-Focused Founder',
                'pain_points': [
                    'Leads fall through cracks due to manual processes',
                    'Team repeats the same work every day',
                    'Decisions are made late, blind, or based on gut feel',
                    'Business was never designed to scale',
                    'Every new customer requires more headcount'
                ],
                'motivations': [
                    'Build systems once and let them compound',
                    'Scale without proportional headcount increase',
                    'Make better decisions faster with AI assistance',
                    'Free up time for strategic work'
                ],
                'decision_criteria': [
                    'Technical depth (not just consultants)',
                    'Automation-first approach',
                    'Founder-led execution',
                    'Systems thinking over tactics',
                    'Proven ROI from automation'
                ]
            },
            {
                'name': 'Agency Owner Seeking Leverage',
                'pain_points': [
                    'Trading hours for dollars (no leverage)',
                    'Operations are manual and chaotic',
                    'Can\'t scale without hiring more people',
                    'Clients need ongoing hand-holding',
                    'Team is overworked and inefficient'
                ],
                'motivations': [
                    'Build leverage into their own business',
                    'Automate client delivery',
                    'Offer automation services to clients',
                    'Transition from service to systems'
                ],
                'decision_criteria': [
                    'Can teach us to do this ourselves',
                    'Focuses on systems, not just projects',
                    'Technical expertise in automation',
                    'Understands agency business model'
                ]
            }
        ],

        'brand_voice': '''Direct, no-BS, Hormozi-style tone. Professional but blunt.

Characteristics:
- Confident (we know our stuff)
- Direct (get to the point)
- Opinionated (clear POV on what works)
- Pragmatic (systems over hype)
- No jargon, no fluff

Words to use: Systems, leverage, compound, multiply, automate, build once, scale
Words to avoid: Innovative, cutting-edge, revolutionary, synergy, best-in-class

Voice Example: "Most agencies sell hours. We sell leverage. If you're hiring people to do work that could be automated, you're burning money. We fix that."''',

        'messaging_pillars': [
            {
                'pillar': 'Leverage Over Hours',
                'message': 'Stop trading time for money. Build systems that multiply effort.',
                'proof_points': [
                    'Automation systems that run 24/7',
                    'AI agents that handle repetitive tasks',
                    'Systems that scale without headcount'
                ]
            },
            {
                'pillar': 'Automation First',
                'message': 'Fix the engine before adding fuel. Automation before marketing.',
                'proof_points': [
                    'Audit & identify automation leverage',
                    'Build systems before scaling traffic',
                    'Marketing only after foundation is solid'
                ]
            },
            {
                'pillar': 'Founder-Led Technical Execution',
                'message': 'No account managers. Work directly with technical experts.',
                'proof_points': [
                    'Deep technical capabilities (AI + full stack)',
                    'Founder-led problem solving',
                    'Systems > tactics > tools prioritization'
                ]
            }
        ]
    }

    print("Business Information Loaded:")
    print(f"  - Business: {business_info['business_name']}")
    print(f"  - Services: AI & Automation (Priority 1), Web Dev (Priority 2), Marketing (Priority 3)")
    print(f"  - Voice: Direct, no-BS, Hormozi-style")
    print(f"  - Positioning: Leverage over hours, automation-first")
    print()
    print("Generating high-quality copywriting using Claude Opus 4.5...")
    print("This will take 3-5 minutes (multiple copywriting passes)")
    print()

    # Generate content
    generator = WebsiteContentGenerator()
    generator.load_strategy_foundation(foundation)

    try:
        content = generator.generate_full_content()

        print("\n" + "="*60)
        print("[SUCCESS] NexusPoint Website Content Complete!")
        print("="*60)
        print("\nYour copywriting documents are ready in the .tmp/ directory:")
        print("  - Word Doc (.docx) - Complete, ready-to-use copy")
        print("  - PDF (.pdf) - Summary version")
        print("\n[LOCATION] .tmp/")
        print("\nWhat's Inside:")
        print("  + Homepage Copy (hero, problem, solution, how it works, social proof, CTA)")
        print("  + Service Pages Copy (AI & Automation, Web Development, Digital Marketing)")
        print("  + About Page Copy (origin story, values, team)")
        print("  + Contact Page Copy (form labels, CTAs, supporting text)")
        print("  + Pricing Page Copy (if applicable)")
        print("  + FAQ Page Copy (organized by category)")
        print("  + Meta Content (page titles, descriptions, error messages)")
        print("\nNext Steps:")
        print("  1. Review the complete copywriting document")
        print("  2. Adjust tone to match exact NexusPoint voice (more or less direct)")
        print("  3. Add specific client results/metrics where applicable")
        print("  4. Hand to designer for visual mockups")
        print("  5. Hand to developer for implementation")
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
