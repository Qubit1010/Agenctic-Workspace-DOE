#!/usr/bin/env python3
"""
High-Quality Discovery & Planning Generator
Focuses ONLY on strategic foundation and planning - NOT content creation

Uses Claude Opus 4.5 for superior analysis quality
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
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
    from reportlab.lib import colors
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("Warning: reportlab not installed. PDF generation will be skipped.")


class DiscoveryPlanningGenerator:
    """Generates high-quality Discovery & Planning documentation using Claude Opus 4.5"""

    def __init__(self):
        self.business_info = {}
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.tmp_dir = Path(".tmp")
        self.tmp_dir.mkdir(exist_ok=True)

        # Initialize Anthropic client
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = "claude-opus-4-20250514"  # Opus 4.5

    def gather_business_info(self, info_dict):
        """Store business information from user"""
        self.business_info = info_dict

    def _call_claude(self, prompt, max_tokens=16000):
        """Call Claude Opus 4.5 for high-quality analysis"""
        print(f"  [Calling Claude Opus 4.5 for analysis...]")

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

    def generate_discovery_strategy(self):
        """Phase 1: Discovery & Strategy (High Quality)"""
        print("\n[Phase 1: Discovery & Strategy]")
        print("Generating deep analysis using Claude Opus 4.5...\n")

        business_name = self.business_info.get('business_name', 'Business')
        services = self.business_info.get('core_services', '')
        mission = self.business_info.get('mission', '')
        operations = self.business_info.get('operations', '')
        strategic_direction = self.business_info.get('strategic_direction', '')
        industry = self.business_info.get('industry', 'general business')
        target_size = self.business_info.get('target_company_size', 'SMB to Mid-market')

        discovery = {}

        # 1.1 Business Goals Analysis
        print("  > Analyzing business goals...")
        goals_prompt = f"""You are a senior business strategist analyzing a company's digital strategy needs.

Company: {business_name}
Services: {services}
Mission: {mission}
Operations: {operations}
Strategic Direction: {strategic_direction}
Industry: {industry}
Target Market: {target_size}

Task: Conduct a deep business goals analysis for their website strategy.

Output a detailed JSON structure with:
1. primary_objectives: Array of 3-5 specific, measurable primary business objectives for the website (not generic - specific to THIS business)
2. secondary_objectives: Array of 2-4 secondary objectives
3. revenue_model: Detailed explanation of how the website contributes to revenue (2-3 sentences)
4. conversion_goals: Specific conversion targets with rationale
5. success_criteria: What "winning" looks like (specific metrics and outcomes)
6. business_constraints: Any constraints or requirements (budget, timeline, technical, compliance)

Be SPECIFIC to this business. Avoid generic template answers. Think deeply about their unique situation.

Return ONLY valid JSON, no markdown formatting."""

        goals_response = self._call_claude(goals_prompt)
        if goals_response:
            try:
                discovery['business_goals'] = json.loads(goals_response)
            except:
                discovery['business_goals'] = {"error": "Failed to parse response", "raw": goals_response}

        # 1.2 Market & Competitive Analysis
        print("  > Conducting competitive analysis...")
        competitive_prompt = f"""You are a market research analyst conducting competitive analysis.

Company: {business_name}
Services: {services}
Industry: {industry}
Positioning: {mission}
Strategic Direction: {strategic_direction}

Task: Conduct a comprehensive competitive analysis for their website strategy.

Output a detailed JSON structure with:
1. competitive_landscape: Overview of the competitive environment (2-3 sentences)
2. competitors: Array of 5-7 likely competitors with:
   - name: Competitor name (can be "Competitor A" if you don't know specific names, but describe their type)
   - positioning: How they position themselves
   - strengths: Array of 3-4 key strengths
   - weaknesses: Array of 3-4 vulnerabilities or gaps
   - website_approach: How they use their website (messaging, structure, features)
3. competitive_matrix: Key dimensions of competition (price, quality, service, speed, specialization, etc.)
4. feature_gaps: Specific features competitors lack that THIS business could own
5. messaging_analysis: How competitors talk vs. how THIS business should differentiate
6. positioning_recommendation: Specific positioning strategy with detailed rationale (3-4 sentences)
7. differentiation_opportunities: Top 3-5 opportunities ranked by impact

Be SPECIFIC and INSIGHTFUL. Think deeply about the competitive dynamics in this industry.

Return ONLY valid JSON, no markdown formatting."""

        competitive_response = self._call_claude(competitive_prompt, max_tokens=20000)
        if competitive_response:
            try:
                discovery['competitive_analysis'] = json.loads(competitive_response)
            except:
                discovery['competitive_analysis'] = {"error": "Failed to parse response", "raw": competitive_response}

        # 1.3 Target Audience & Personas
        print("  > Developing buyer personas...")
        persona_prompt = f"""You are a customer research expert creating detailed buyer personas.

Company: {business_name}
Services: {services}
Target Market: {target_size}
Industry: {industry}
How They Operate: {operations}

Task: Create 2-4 detailed, actionable buyer personas for this business.

Output a detailed JSON structure with:
personas: Array of 2-4 persona objects, each with:
  - name: Persona name/title (e.g., "Technical Buyer - VP Engineering")
  - priority: "primary", "secondary", or "tertiary"
  - demographics:
      - age_range
      - title
      - company_size
      - industry
      - technical_level
  - psychographics:
      - values: Array of 3-4 core values
      - motivations: Array of 3-4 key motivations
      - fears: Array of 2-3 fears/concerns
      - aspirations: What they want to achieve
  - behavioral_patterns:
      - research_behavior: How they research solutions
      - decision_process: How they make buying decisions
      - buying_timeline: Typical timeline from awareness to purchase
      - preferred_channels: Where they consume information
  - pain_points: Array of 4-6 specific, detailed pain points (not generic)
  - goals: Array of 3-4 specific goals
  - objections: Array of 3-4 common objections or barriers to purchase
  - decision_criteria: Array of 4-6 criteria they evaluate (prioritized)
  - information_needs: Array of 5-7 questions they need answered
  - journey_stage_focus: Which stage they typically enter at (awareness, consideration, decision)

Be HIGHLY SPECIFIC to this business and industry. Avoid generic B2B personas. Make them actionable.

Return ONLY valid JSON, no markdown formatting."""

        persona_response = self._call_claude(persona_prompt, max_tokens=20000)
        if persona_response:
            try:
                discovery['personas'] = json.loads(persona_response)
            except:
                discovery['personas'] = {"error": "Failed to parse response", "raw": persona_response}

        # 1.4 Value Proposition & Messaging
        print("  > Crafting value proposition and messaging...")
        messaging_prompt = f"""You are a positioning strategist crafting messaging for a company.

Company: {business_name}
Services: {services}
Mission/Positioning: {mission}
How They Operate: {operations}
Strategic Direction: {strategic_direction}
Competitive Insights: They need to differentiate in a crowded market

Task: Develop a clear, differentiated value proposition and messaging framework.

Output a detailed JSON structure with:
1. core_value_proposition: One sentence that captures what they do, for whom, and why it's different (specific, not generic)
2. supporting_value_props: Array of 3-5 supporting value propositions (sentences)
3. messaging_pillars: Array of 3-5 key themes, each with:
   - pillar: Name of the pillar
   - message: Key message (1-2 sentences)
   - proof_points: Array of 3-4 specific proof points
   - differentiation: How this differentiates from competitors
4. brand_voice:
   - personality: Array of 3-5 personality traits
   - tone_spectrum: Object with keys like formal_to_casual, serious_to_playful (values 1-10)
   - communication_principles: Array of 3-5 principles
5. credibility_markers: Array of 4-6 specific credibility markers (numbers, testimonials, awards, etc.)
6. messaging_dos: Array of 3-5 messaging do's
7. messaging_donts: Array of 3-5 messaging don'ts
8. competitive_messaging_comparison: How their messaging should differ from typical competitors

Be SPECIFIC and DISTINCTIVE. Avoid generic B2B platitudes.

Return ONLY valid JSON, no markdown formatting."""

        messaging_response = self._call_claude(messaging_prompt, max_tokens=20000)
        if messaging_response:
            try:
                discovery['messaging'] = json.loads(messaging_response)
            except:
                discovery['messaging'] = {"error": "Failed to parse response", "raw": messaging_response}

        # 1.5 Success Metrics & KPIs
        print("  > Defining success metrics...")
        metrics_prompt = f"""You are a digital analytics strategist defining success metrics.

Company: {business_name}
Services: {services}
Business Model: {mission}
Target Market: {target_size}
Industry: {industry}

Task: Define measurable, realistic success metrics for their website.

Output a detailed JSON structure with:
1. primary_kpis: Array of 3-4 primary KPIs, each with:
   - metric: Name of the metric
   - target: Specific target (with numbers)
   - measurement_method: How to track it
   - rationale: Why this metric matters (2-3 sentences)
   - benchmark: Industry benchmark or comparable range
2. secondary_metrics: Array of 4-6 secondary metrics (same structure)
3. analytics_requirements:
   - platforms: Array of required analytics platforms
   - events_to_track: Array of 5-10 specific events
   - conversion_funnels: Array of 2-3 key funnels to set up
   - reporting_frequency: How often to review metrics
4. roi_model:
   - ltv_target: Estimated customer lifetime value
   - cac_target: Target customer acquisition cost
   - ltv_to_cac_ratio: Target ratio
   - payback_period: Expected payback period
   - break_even_analysis: When website investment breaks even
5. baseline_assumptions: If redesign, what are current baseline metrics (or industry averages if new site)
6. measurement_framework: How to evaluate success (specific criteria)

Be REALISTIC and tie metrics to actual business impact. Avoid vanity metrics.

Return ONLY valid JSON, no markdown formatting."""

        metrics_response = self._call_claude(metrics_prompt, max_tokens=16000)
        if metrics_response:
            try:
                discovery['metrics'] = json.loads(metrics_response)
            except:
                discovery['metrics'] = {"error": "Failed to parse response", "raw": metrics_response}

        print("[Phase 1 Complete]\n")
        return discovery

    def generate_planning_ia(self):
        """Phase 2: Planning & Information Architecture (High Quality)"""
        print("[Phase 2: Planning & Information Architecture]")
        print("Generating detailed planning using Claude Opus 4.5...\n")

        business_name = self.business_info.get('business_name', 'Business')
        services = self.business_info.get('core_services', '')
        current_state = self.business_info.get('current_state', 'No existing website')

        planning = {}

        # 2.1 Content Audit (if applicable)
        print("  > Analyzing content requirements...")
        content_audit_prompt = f"""You are a content strategist conducting a content audit and requirements analysis.

Company: {business_name}
Services: {services}
Current State: {current_state}

Task: Conduct a content audit (if existing site) and define content requirements.

Output a detailed JSON structure with:
1. current_state_assessment: Analysis of existing site (if any) - what works, what doesn't (2-3 sentences)
2. content_types_needed: Array of content types required, each with:
   - type: Name of content type (e.g., "Service pages", "Case studies", "Blog posts")
   - quantity: How many needed
   - priority: "critical", "high", "medium", "low"
   - purpose: Why this content is needed
3. content_gaps: Array of 3-5 specific content gaps to address
4. content_prioritization: Breakdown by phase:
   - phase_1_mvp: Critical content for launch
   - phase_2_expansion: Next priority content
   - phase_3_optimization: Nice-to-have content
5. content_management_needs: What needs to be editable vs. static

Be SPECIFIC about what content is needed and why.

Return ONLY valid JSON, no markdown formatting."""

        content_response = self._call_claude(content_audit_prompt)
        if content_response:
            try:
                planning['content_audit'] = json.loads(content_response)
            except:
                planning['content_audit'] = {"error": "Failed to parse response", "raw": content_response}

        # 2.2 Sitemap & IA
        print("  > Designing sitemap and information architecture...")
        sitemap_prompt = f"""You are an information architect designing the sitemap for a website.

Company: {business_name}
Services: {services}
Target Audience: Based on personas (decision makers, technical users, end users)

Task: Design a comprehensive, logical sitemap with clear information architecture.

Output a detailed JSON structure with:
1. primary_navigation: Array of 5-7 top-level pages, each with:
   - page_name
   - url_slug
   - priority: "critical", "high", "medium", "low"
   - purpose: Why this page exists (1 sentence)
   - target_persona: Which persona(s) this page serves
   - children: Array of child pages (same structure, recursive)
2. secondary_navigation: Array of 2-4 secondary nav items (pricing, login, contact, etc.)
3. footer_navigation: Object with categories (Company, Services, Resources, Legal)
4. utility_pages: Array of utility pages (404, privacy, terms, sitemap, search results)
5. url_structure_strategy:
   - format: Naming convention (e.g., /category/page-name)
   - examples: Array of 5-7 example URLs
   - rules: Array of 3-5 URL rules (lowercase, hyphens, etc.)
6. mobile_navigation_strategy: How navigation adapts for mobile
7. scalability_considerations: How site structure allows for future growth
8. page_priority_matrix: Which pages are critical vs. nice-to-have

Be LOGICAL and USER-CENTRIC. Structure should make intuitive sense.

Return ONLY valid JSON, no markdown formatting."""

        sitemap_response = self._call_claude(sitemap_prompt, max_tokens=20000)
        if sitemap_response:
            try:
                planning['sitemap'] = json.loads(sitemap_response)
            except:
                planning['sitemap'] = {"error": "Failed to parse response", "raw": sitemap_response}

        # 2.3 User Journey Mapping
        print("  > Mapping user journeys...")
        journey_prompt = f"""You are a UX strategist mapping user journeys for a website.

Company: {business_name}
Services: {services}
Personas: Primary decision maker, end user/influencer, technical evaluator

Task: Map 3-5 detailed user journeys from entry to conversion.

Output a detailed JSON structure with:
journeys: Array of 3-5 journey objects, each with:
  - journey_name: Descriptive name
  - persona: Which persona this journey is for
  - entry_point: How they arrive (organic search, paid ad, referral, direct, etc.)
  - goal: What the user wants to accomplish
  - steps: Array of journey steps, each with:
      - step_number
      - page: Which page they're on
      - user_goal: What they want at this stage
      - questions: Array of 2-4 questions user has
      - content_needs: Array of 2-4 content elements needed
      - cta: Primary call-to-action
      - alternative_paths: Possible next steps
  - conversion_goal: Final conversion action
  - expected_metrics:
      - pages_visited: Average pages in journey
      - time_spent: Average time
      - conversion_rate: Expected conversion rate
  - friction_points: Array of 2-4 potential friction points
  - optimization_opportunities: Array of 2-3 ways to improve journey

Be DETAILED and REALISTIC. Map actual user behavior, not idealized flows.

Return ONLY valid JSON, no markdown formatting."""

        journey_response = self._call_claude(journey_prompt, max_tokens=20000)
        if journey_response:
            try:
                planning['user_journeys'] = json.loads(journey_response)
            except:
                planning['user_journeys'] = {"error": "Failed to parse response", "raw": journey_response}

        # 2.4 Feature Requirements
        print("  > Defining feature requirements...")
        features_prompt = f"""You are a product manager defining feature requirements for a website.

Company: {business_name}
Services: {services}
Operations: {self.business_info.get('operations', '')}

Task: Define comprehensive feature requirements and functionality.

Output a detailed JSON structure with:
1. essential_features: Array of critical features, each with:
   - feature_name
   - description: What it does (2-3 sentences)
   - user_story: As a [user], I want [feature] so that [benefit]
   - requirements: Array of 3-5 specific technical requirements
   - acceptance_criteria: Array of 2-4 criteria for "done"
   - complexity: "low", "medium", "high"
   - priority: "must_have", "should_have", "nice_to_have"
2. integration_requirements: Array of integrations needed, each with:
   - platform: Name of platform (CRM, email, analytics, etc.)
   - purpose: Why this integration is needed
   - data_flow: What data flows where
   - technical_requirements: Specific technical needs
3. form_specifications: For each form, specify:
   - form_name
   - purpose
   - fields: Array of fields with type, validation, required/optional
   - submission_flow: What happens after submit
   - error_handling: How errors are handled
4. user_account_features: If login/accounts needed, specify requirements
5. ecommerce_payment_features: If payments needed, specify requirements
6. third_party_tools: Array of third-party tools needed (chat, booking, etc.)
7. performance_requirements:
   - page_load_targets: Specific targets
   - mobile_performance: Mobile-specific requirements
   - accessibility: WCAG compliance level
8. security_requirements: SSL, data protection, compliance needs

Be COMPREHENSIVE and SPECIFIC. Think through the full feature set.

Return ONLY valid JSON, no markdown formatting."""

        features_response = self._call_claude(features_prompt, max_tokens=20000)
        if features_response:
            try:
                planning['features'] = json.loads(features_response)
            except:
                planning['features'] = {"error": "Failed to parse response", "raw": features_response}

        # 2.5 Tech Stack Recommendation
        print("  > Recommending tech stack...")
        tech_prompt = f"""You are a technical architect recommending a tech stack for a website.

Company: {business_name}
Services: {services}
Requirements: {self.business_info.get('operations', '')}
Target Market: {self.business_info.get('target_company_size', 'SMB')}

Task: Evaluate platforms and make a specific recommendation with rationale.

Output a detailed JSON structure with:
1. recommendation: Primary platform recommendation (Webflow, WordPress, Next.js, etc.)
2. rationale: Detailed reasoning for recommendation (4-6 sentences)
3. fit_analysis: Why this platform fits THIS business's needs
4. alternatives: Array of 2-3 alternative platforms, each with:
   - platform_name
   - pros: Array of 3-5 pros
   - cons: Array of 3-5 cons
   - best_for: When to choose this option
   - cost_comparison: Relative cost vs. recommendation
5. hosting_recommendation:
   - provider: Recommended hosting provider
   - rationale: Why this provider
   - infrastructure: Technical infrastructure needs
   - cost: Estimated monthly cost
6. performance_strategy:
   - page_speed_targets: Specific targets (PageSpeed score, TTFB, FCP, LCP)
   - optimization_tactics: Array of 4-6 specific tactics
   - cdn_recommendation: CDN provider and reasoning
   - caching_strategy: How caching will work
7. security_infrastructure:
   - ssl_certificate: How SSL is handled
   - backups: Backup strategy and frequency
   - security_monitoring: How security is monitored
   - compliance: Any compliance requirements (GDPR, HIPAA, etc.)
8. cost_breakdown:
   - initial_costs: One-time costs (setup, design, dev)
   - ongoing_costs: Monthly/annual costs (hosting, tools, maintenance)
   - scaling_costs: How costs change with growth
9. implementation_complexity:
   - complexity_rating: "low", "medium", "high"
   - timeline_estimate: Realistic timeline for build
   - team_requirements: What skills/roles are needed
   - risks: Array of 2-4 technical risks

Be OPINIONATED and PRACTICAL. Make a clear recommendation with solid reasoning.

Return ONLY valid JSON, no markdown formatting."""

        tech_response = self._call_claude(tech_prompt, max_tokens=20000)
        if tech_response:
            try:
                planning['tech_stack'] = json.loads(tech_response)
            except:
                planning['tech_stack'] = {"error": "Failed to parse response", "raw": tech_response}

        # 2.6 Wireframes & Content Requirements
        print("  > Defining wireframes and content requirements...")
        wireframe_prompt = f"""You are a UX designer defining wireframes and content requirements.

Company: {business_name}
Services: {services}

Task: Define high-level wireframes and content requirements for key page templates.

Output a detailed JSON structure with:
page_templates: Array of 5-10 key page templates, each with:
  - template_name: (e.g., "Homepage", "Service detail page", "About page")
  - purpose: Purpose of this page (1-2 sentences)
  - target_personas: Array of personas this page serves
  - content_blocks: Array of content blocks (in order), each with:
      - block_name: (e.g., "Hero", "Features grid", "Testimonials", "CTA")
      - position: "above_fold", "mid_page", "below_fold"
      - priority: "critical", "high", "medium", "low"
      - content_requirements: Specific content needed
      - design_notes: Design considerations (2-3 sentences)
  - responsive_considerations: How page adapts for mobile/tablet
  - cms_requirements: What content should be editable
  - conversion_elements: Where CTAs and conversion elements appear
  - estimated_scroll_depth: How far user typically scrolls

Be STRUCTURED and DETAILED. Give clear direction for design and development.

Return ONLY valid JSON, no markdown formatting."""

        wireframe_response = self._call_claude(wireframe_prompt, max_tokens=20000)
        if wireframe_response:
            try:
                planning['wireframes'] = json.loads(wireframe_response)
            except:
                planning['wireframes'] = {"error": "Failed to parse response", "raw": wireframe_response}

        print("[Phase 2 Complete]\n")
        return planning

    def generate_implementation_roadmap(self):
        """Generate implementation roadmap"""
        print("  > Creating implementation roadmap...")

        roadmap_prompt = f"""You are a project manager creating an implementation roadmap for a website project.

Company: {self.business_info.get('business_name', 'Business')}

Task: Create a realistic, phased implementation roadmap.

Output a detailed JSON structure with:
phases: Array of 4-6 phases, each with:
  - phase_name
  - timeline: Duration (e.g., "2-3 weeks")
  - objectives: Array of 2-4 key objectives
  - tasks: Array of 5-10 specific tasks
  - deliverables: Array of 2-4 deliverables
  - dependencies: What must be done before this phase
  - team_roles: Array of roles needed (designer, developer, copywriter, etc.)
  - risks: Array of 1-3 risks and mitigation strategies
  - success_criteria: How to know this phase is complete

Be REALISTIC about timelines and SPECIFIC about tasks.

Return ONLY valid JSON, no markdown formatting."""

        roadmap_response = self._call_claude(roadmap_prompt, max_tokens=16000)
        if roadmap_response:
            try:
                return json.loads(roadmap_response)
            except:
                return {"error": "Failed to parse response", "raw": roadmap_response}

        return {}

    def generate_full_document(self):
        """Generate complete Discovery & Planning document"""
        print("\n[Generating High-Quality Discovery & Planning Document]")
        print("Using Claude Opus 4.5 for superior analysis quality\n")
        print("="*60)

        # Generate both phases
        discovery = self.generate_discovery_strategy()
        planning = self.generate_planning_ia()
        roadmap = self.generate_implementation_roadmap()

        # Create documents
        docx_path = self._create_docx(discovery, planning, roadmap)

        if PDF_AVAILABLE:
            pdf_path = self._create_pdf(discovery, planning, roadmap)

        print("\n" + "="*60)
        print("[SUCCESS] Discovery & Planning Generation Complete!")
        print("="*60)

        return discovery, planning, roadmap

    def _create_docx(self, discovery, planning, roadmap):
        """Create Word document"""
        print("\n[Creating Word document...]")

        doc = Document()
        business_name = self.business_info.get('business_name', 'Business')

        # Set default styles
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Calibri'
        font.size = Pt(11)

        # Title page
        title = doc.add_heading(f'Website Discovery & Planning Strategy', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        subtitle = doc.add_paragraph(f'{business_name}')
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle_format = subtitle.runs[0]
        subtitle_format.font.size = Pt(18)

        date_para = doc.add_paragraph(f'Generated: {datetime.now().strftime("%B %d, %Y")}')
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_page_break()

        # Executive Summary
        doc.add_heading('Executive Summary', 1)
        doc.add_paragraph(
            f'This document provides comprehensive Discovery & Strategy and Planning & Information Architecture for {business_name}. '
            f'It focuses on strategic foundation and structural planning—the "what" and "why" before the "how" of content creation.'
        )
        doc.add_paragraph(
            'This analysis was generated using Claude Opus 4.5 for superior strategic depth and quality.'
        )

        doc.add_page_break()

        # Table of Contents
        doc.add_heading('Table of Contents', 1)
        doc.add_paragraph('Part 1: Discovery & Strategy')
        doc.add_paragraph('  1.1 Business Goals Analysis')
        doc.add_paragraph('  1.2 Market & Competitive Analysis')
        doc.add_paragraph('  1.3 Target Audience & Personas')
        doc.add_paragraph('  1.4 Value Proposition & Messaging Framework')
        doc.add_paragraph('  1.5 Success Metrics & KPIs')
        doc.add_paragraph('Part 2: Planning & Information Architecture')
        doc.add_paragraph('  2.1 Content Audit & Requirements')
        doc.add_paragraph('  2.2 Sitemap & Information Architecture')
        doc.add_paragraph('  2.3 User Journey Mapping')
        doc.add_paragraph('  2.4 Feature Requirements & Functionality')
        doc.add_paragraph('  2.5 Tech Stack & Platform Recommendation')
        doc.add_paragraph('  2.6 Wireframes & Content Requirements')
        doc.add_paragraph('Part 3: Implementation Roadmap')

        doc.add_page_break()

        # Part 1: Discovery & Strategy
        doc.add_heading('Part 1: Discovery & Strategy', 1)

        # Section 1.1: Business Goals
        doc.add_heading('1.1 Business Goals Analysis', 2)
        if 'business_goals' in discovery and 'error' not in discovery['business_goals']:
            goals = discovery['business_goals']

            if 'primary_objectives' in goals:
                doc.add_heading('Primary Objectives', 3)
                for obj in goals['primary_objectives']:
                    doc.add_paragraph(obj, style='List Bullet')

            if 'secondary_objectives' in goals:
                doc.add_heading('Secondary Objectives', 3)
                for obj in goals['secondary_objectives']:
                    doc.add_paragraph(obj, style='List Bullet')

            if 'revenue_model' in goals:
                doc.add_heading('Revenue Model', 3)
                doc.add_paragraph(goals['revenue_model'])

            if 'conversion_goals' in goals:
                doc.add_heading('Conversion Goals', 3)
                if isinstance(goals['conversion_goals'], dict):
                    for key, value in goals['conversion_goals'].items():
                        doc.add_paragraph(f"{key.replace('_', ' ').title()}: {value}")
                elif isinstance(goals['conversion_goals'], list):
                    for goal in goals['conversion_goals']:
                        doc.add_paragraph(str(goal), style='List Bullet')
                else:
                    doc.add_paragraph(str(goals['conversion_goals']))

            if 'success_criteria' in goals:
                doc.add_heading('Success Criteria', 3)
                if isinstance(goals['success_criteria'], dict):
                    for key, value in goals['success_criteria'].items():
                        doc.add_paragraph(f"{key.replace('_', ' ').title()}: {value}")
                elif isinstance(goals['success_criteria'], list):
                    for criteria in goals['success_criteria']:
                        doc.add_paragraph(str(criteria), style='List Bullet')
                else:
                    doc.add_paragraph(str(goals['success_criteria']))

        # Section 1.2: Competitive Analysis
        doc.add_heading('1.2 Market & Competitive Analysis', 2)
        if 'competitive_analysis' in discovery and 'error' not in discovery['competitive_analysis']:
            comp = discovery['competitive_analysis']

            if 'competitive_landscape' in comp:
                doc.add_heading('Competitive Landscape', 3)
                doc.add_paragraph(comp['competitive_landscape'])

            if 'competitors' in comp:
                doc.add_heading('Competitor Profiles', 3)
                for competitor in comp['competitors']:
                    doc.add_heading(competitor.get('name', 'Competitor'), 4)
                    doc.add_paragraph(f"Positioning: {competitor.get('positioning', 'N/A')}")
                    if 'strengths' in competitor:
                        doc.add_paragraph('Strengths:')
                        for strength in competitor['strengths']:
                            doc.add_paragraph(strength, style='List Bullet')
                    if 'weaknesses' in competitor:
                        doc.add_paragraph('Weaknesses:')
                        for weakness in competitor['weaknesses']:
                            doc.add_paragraph(weakness, style='List Bullet')

            if 'positioning_recommendation' in comp:
                doc.add_heading('Positioning Recommendation', 3)
                doc.add_paragraph(comp['positioning_recommendation'])

            if 'differentiation_opportunities' in comp:
                doc.add_heading('Differentiation Opportunities', 3)
                for opp in comp['differentiation_opportunities']:
                    if isinstance(opp, dict):
                        # Format dictionary as readable text
                        opp_name = opp.get('opportunity', opp.get('name', 'Opportunity'))
                        opp_impact = opp.get('impact', opp.get('description', ''))
                        doc.add_paragraph(f"{opp_name}: {opp_impact}", style='List Bullet')
                    else:
                        doc.add_paragraph(str(opp), style='List Bullet')

        # Section 1.3: Personas
        doc.add_heading('1.3 Target Audience & Buyer Personas', 2)
        if 'personas' in discovery and 'error' not in discovery['personas']:
            personas_data = discovery['personas']
            if 'personas' in personas_data:
                for persona in personas_data['personas']:
                    doc.add_heading(persona.get('name', 'Persona'), 3)
                    doc.add_paragraph(f"Priority: {persona.get('priority', 'N/A')}")

                    if 'demographics' in persona:
                        doc.add_heading('Demographics', 4)
                        for key, value in persona['demographics'].items():
                            doc.add_paragraph(f"{key.replace('_', ' ').title()}: {value}")

                    if 'pain_points' in persona:
                        doc.add_heading('Pain Points', 4)
                        for pain in persona['pain_points']:
                            doc.add_paragraph(pain, style='List Bullet')

                    if 'goals' in persona:
                        doc.add_heading('Goals', 4)
                        for goal in persona['goals']:
                            doc.add_paragraph(goal, style='List Bullet')

                    if 'decision_criteria' in persona:
                        doc.add_heading('Decision Criteria', 4)
                        for criteria in persona['decision_criteria']:
                            doc.add_paragraph(criteria, style='List Bullet')

        # Section 1.4: Messaging
        doc.add_heading('1.4 Value Proposition & Messaging Framework', 2)
        if 'messaging' in discovery and 'error' not in discovery['messaging']:
            msg = discovery['messaging']

            if 'core_value_proposition' in msg:
                doc.add_heading('Core Value Proposition', 3)
                doc.add_paragraph(msg['core_value_proposition'])

            if 'supporting_value_props' in msg:
                doc.add_heading('Supporting Value Propositions', 3)
                for svp in msg['supporting_value_props']:
                    doc.add_paragraph(svp, style='List Bullet')

            if 'messaging_pillars' in msg:
                doc.add_heading('Messaging Pillars', 3)
                for pillar in msg['messaging_pillars']:
                    doc.add_heading(pillar.get('pillar', 'Pillar'), 4)
                    doc.add_paragraph(f"Message: {pillar.get('message', '')}")
                    if 'proof_points' in pillar:
                        doc.add_paragraph('Proof Points:')
                        for proof in pillar['proof_points']:
                            doc.add_paragraph(proof, style='List Bullet')

        # Section 1.5: Metrics
        doc.add_heading('1.5 Success Metrics & KPIs', 2)
        if 'metrics' in discovery and 'error' not in discovery['metrics']:
            metrics = discovery['metrics']

            if 'primary_kpis' in metrics:
                doc.add_heading('Primary KPIs', 3)
                for kpi in metrics['primary_kpis']:
                    doc.add_paragraph(f"{kpi.get('metric', 'Metric')}: {kpi.get('target', 'N/A')}")
                    if 'rationale' in kpi:
                        doc.add_paragraph(f"  Rationale: {kpi['rationale']}", style='List Bullet')

            if 'roi_model' in metrics:
                doc.add_heading('ROI Model', 3)
                for key, value in metrics['roi_model'].items():
                    doc.add_paragraph(f"{key.replace('_', ' ').title()}: {value}")

        doc.add_page_break()

        # Part 2: Planning & IA
        doc.add_heading('Part 2: Planning & Information Architecture', 1)

        # Section 2.1: Content Audit
        doc.add_heading('2.1 Content Audit & Requirements', 2)
        if 'content_audit' in planning and 'error' not in planning['content_audit']:
            content = planning['content_audit']

            if 'current_state_assessment' in content:
                doc.add_heading('Current State', 3)
                doc.add_paragraph(content['current_state_assessment'])

            if 'content_types_needed' in content:
                doc.add_heading('Content Types Needed', 3)
                for ctype in content['content_types_needed']:
                    doc.add_paragraph(f"{ctype.get('type', 'Content')}: {ctype.get('purpose', '')}")

        # Section 2.2: Sitemap
        doc.add_heading('2.2 Sitemap & Information Architecture', 2)
        if 'sitemap' in planning and 'error' not in planning['sitemap']:
            sitemap = planning['sitemap']

            if 'primary_navigation' in sitemap:
                doc.add_heading('Primary Navigation', 3)
                for page in sitemap['primary_navigation']:
                    doc.add_paragraph(f"{page.get('page_name', 'Page')}: {page.get('purpose', '')}")

        # Section 2.3: User Journeys
        doc.add_heading('2.3 User Journey Mapping', 2)
        if 'user_journeys' in planning and 'error' not in planning['user_journeys']:
            journeys = planning['user_journeys']
            if 'journeys' in journeys:
                for journey in journeys['journeys']:
                    doc.add_heading(journey.get('journey_name', 'Journey'), 3)
                    doc.add_paragraph(f"Persona: {journey.get('persona', 'N/A')}")
                    doc.add_paragraph(f"Entry Point: {journey.get('entry_point', 'N/A')}")
                    doc.add_paragraph(f"Goal: {journey.get('goal', 'N/A')}")

        # Section 2.4: Features
        doc.add_heading('2.4 Feature Requirements & Functionality', 2)
        if 'features' in planning and 'error' not in planning['features']:
            features = planning['features']

            if 'essential_features' in features:
                doc.add_heading('Essential Features', 3)
                for feature in features['essential_features']:
                    doc.add_heading(feature.get('feature_name', 'Feature'), 4)
                    doc.add_paragraph(feature.get('description', ''))

        # Section 2.5: Tech Stack
        doc.add_heading('2.5 Tech Stack & Platform Recommendation', 2)
        if 'tech_stack' in planning and 'error' not in planning['tech_stack']:
            tech = planning['tech_stack']

            if 'recommendation' in tech:
                doc.add_heading('Recommendation', 3)
                doc.add_paragraph(f"Platform: {tech['recommendation']}")

            if 'rationale' in tech:
                doc.add_heading('Rationale', 3)
                doc.add_paragraph(tech['rationale'])

        # Section 2.6: Wireframes
        doc.add_heading('2.6 Wireframes & Content Requirements', 2)
        if 'wireframes' in planning and 'error' not in planning['wireframes']:
            wireframes = planning['wireframes']

            if 'page_templates' in wireframes:
                doc.add_heading('Page Templates', 3)
                for template in wireframes['page_templates']:
                    doc.add_heading(template.get('template_name', 'Template'), 4)
                    doc.add_paragraph(f"Purpose: {template.get('purpose', '')}")

        doc.add_page_break()

        # Part 3: Implementation Roadmap
        doc.add_heading('Part 3: Implementation Roadmap', 1)
        if roadmap and 'phases' in roadmap:
            for phase in roadmap['phases']:
                doc.add_heading(phase.get('phase_name', 'Phase'), 2)
                doc.add_paragraph(f"Timeline: {phase.get('timeline', 'N/A')}")
                if 'objectives' in phase:
                    doc.add_paragraph('Objectives:')
                    for obj in phase['objectives']:
                        doc.add_paragraph(obj, style='List Bullet')
                if 'tasks' in phase:
                    doc.add_paragraph('Tasks:')
                    for task in phase['tasks']:
                        doc.add_paragraph(task, style='List Bullet')

        # Save DOCX
        filename = f"discovery_planning_{business_name.lower().replace(' ', '_')}_{self.timestamp}.docx"
        filepath = self.tmp_dir / filename
        doc.save(str(filepath))

        print(f"[OK] Word document created: {filepath}")
        return filepath

    def _create_pdf(self, discovery, planning, roadmap):
        """Create PDF document (simplified version)"""
        print("[Creating PDF summary...]")

        business_name = self.business_info.get('business_name', 'Business')
        filename = f"discovery_planning_{business_name.lower().replace(' ', '_')}_{self.timestamp}.pdf"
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

        elements.append(Paragraph('Discovery & Planning Strategy', title_style))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f'{business_name}', styles['Title']))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f'Generated: {datetime.now().strftime("%B %d, %Y")}', styles['Normal']))
        elements.append(PageBreak())

        # Content summary
        elements.append(Paragraph('Executive Summary', styles['Heading1']))
        elements.append(Paragraph(
            f'This document provides comprehensive Discovery & Planning analysis for {business_name}. '
            f'For complete details, refer to the Word document version.',
            styles['Normal']
        ))

        doc.build(elements)
        print(f"[OK] PDF created: {filepath}")
        return filepath


def main():
    """Main execution function"""
    print("="*60)
    print("High-Quality Discovery & Planning Generator")
    print("Powered by Claude Opus 4.5")
    print("="*60)
    print()

    # Interactive questionnaire
    print("Let's gather information about your business.\n")

    business_info = {}
    business_info['business_name'] = input("Business Name: ").strip()
    print()

    print("Core Services/Products (describe what you offer):")
    business_info['core_services'] = input("  > ").strip()
    print()

    print("Positioning & Mission:")
    business_info['mission'] = input("  > ").strip()
    print()

    print("How You Operate:")
    business_info['operations'] = input("  > ").strip()
    print()

    print("Strategic Direction:")
    business_info['strategic_direction'] = input("  > ").strip()
    print()

    print("Industry/Vertical:")
    business_info['industry'] = input("  > ").strip()
    print()

    print("Target Company Size (SMB, Mid-market, Enterprise):")
    business_info['target_company_size'] = input("  > ").strip()
    print()

    print("Current State (existing website or starting from scratch):")
    business_info['current_state'] = input("  > ").strip()
    print()

    # Generate strategy
    generator = DiscoveryPlanningGenerator()
    generator.gather_business_info(business_info)

    try:
        discovery, planning, roadmap = generator.generate_full_document()

        print("\nYour Discovery & Planning documents are ready in the .tmp/ directory:")
        print("  - Word Doc (.docx) - Complete strategy with all analysis")
        if PDF_AVAILABLE:
            print("  - PDF (.pdf) - Executive summary version")
        print(f"\n[LOCATION] {Path('.tmp').absolute()}")
        print("\nNext Steps:")
        print("  1. Review the complete strategy document")
        print("  2. Use separate Content Creation workflow to generate copywriting")
        print("  3. Share with design/development team")
        print()

    except Exception as e:
        print(f"\n[ERROR] Generation failed: {e}")
        print("Please check that ANTHROPIC_API_KEY is set in your .env file")


if __name__ == "__main__":
    main()
