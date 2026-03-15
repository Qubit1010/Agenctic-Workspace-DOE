# Website Strategy Framework (DOE)

## Purpose
Generate comprehensive website strategy documentation covering Discovery & Strategy, Planning & Information Architecture, and Content Creation phases. Outputs a complete PDF/DOC with business foundation, sitemap, user journeys, and full website copywriting.

## Inputs
1. **Core Services**: List of services/products offered
2. **Positioning & Mission**: Brand positioning statement and mission
3. **Operations**: How the business operates, processes, team structure
4. **Strategic Direction**: Current goals, growth plans, market position

## Process

### Phase 1: Discovery & Strategy (Foundation)
**Goal**: Understand why the website exists

1. **Business Goals Analysis**
   - Primary objectives (leads, sales, credibility, support)
   - Secondary objectives
   - Revenue model

2. **Target Audience & Buyer Personas**
   - Demographic profiles
   - Pain points & motivations
   - Decision-making criteria
   - User behavior patterns

3. **Competitor Analysis**
   - Direct competitors (3-5)
   - Positioning comparison
   - Feature/content gaps
   - Differentiation opportunities

4. **Core Value Proposition & Messaging**
   - Primary value proposition
   - Key differentiators
   - Messaging pillars (3-5)
   - Brand voice guidelines

5. **Success Metrics (KPIs)**
   - Primary conversion goals
   - Secondary engagement metrics
   - Traffic targets
   - ROI expectations

### Phase 2: Planning & Information Architecture
**Goal**: Decide what goes where

1. **Sitemap Creation**
   - Page hierarchy (homepage → sections → pages)
   - Navigation structure
   - Page priorities
   - URL structure

2. **User Journeys**
   - Entry points
   - Decision paths
   - Conversion funnels
   - Exit/alternative paths

3. **Feature Requirements**
   - Forms & data collection
   - Booking/scheduling systems
   - Live chat integration
   - Payment processing
   - CMS requirements
   - Third-party integrations

4. **Tech Stack Recommendations**
   - Platform evaluation (Webflow, WordPress, Next.js, custom)
   - Hosting requirements
   - Performance considerations
   - Scalability needs

### Phase 3: Content Creation
**Goal**: Say the right thing, clearly

1. **Complete Website Copywriting**
   - Homepage copy (hero, sections, CTAs)
   - Service/product page copy
   - About page copy
   - Contact page copy
   - Supporting pages (FAQ, testimonials, blog framework)
   - Meta descriptions & title tags

2. **Visual Asset Descriptions**
   - Hero images (descriptions for each page)
   - Icon requirements
   - Illustration concepts
   - Image placement strategy

3. **SEO Foundations**
   - Primary keywords per page
   - Search intent mapping
   - Content hierarchy for SEO
   - Internal linking strategy

4. **Brand Voice Alignment**
   - Tone guidelines
   - Writing style rules
   - Do's and don'ts
   - Example phrases

## Execution

Run the Python script:
```bash
python execution/generate_website_strategy.py
```

The script will:
1. Present interactive questionnaire to gather business info
2. Process inputs through each phase
3. Generate structured strategy document
4. Output as PDF and DOCX in `.tmp/` directory
5. Display summary with file locations

## Output Format

**File**: `.tmp/website_strategy_[businessname]_[date].pdf` and `.docx`

**Document Structure**:
1. Executive Summary
2. Discovery & Strategy Section
   - Business Goals
   - Target Audience & Personas
   - Competitor Analysis
   - Value Proposition & Messaging
   - Success Metrics
3. Planning & IA Section
   - Complete Sitemap (visual diagram)
   - User Journey Maps
   - Feature Requirements List
   - Tech Stack Recommendations
4. Content Creation Section
   - Full Website Copywriting (page by page)
   - Visual Asset Requirements
   - SEO Strategy
   - Brand Voice Guidelines
5. Implementation Roadmap

## Edge Cases

- **Insufficient business info**: Script prompts with specific follow-up questions
- **Multiple target audiences**: Create separate personas and journeys for each
- **Complex service offerings**: Group into categories before detailing
- **Unclear positioning**: Conduct competitor analysis first, then derive positioning
- **Budget constraints**: Prioritize features into MVP vs future phases

## Success Criteria

- Complete document covers all 3 phases
- Full website copy is written and ready to use
- Sitemap is clear and actionable
- User journeys map to business goals
- Client can hand document directly to developer/designer

## Improvement Log

- Initial creation: 2026-01-05
