#!/usr/bin/env python3
"""
Website Strategy Framework Generator
Generates comprehensive website strategy documentation with full copywriting
"""

import os
import json
from datetime import datetime
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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


class WebsiteStrategyGenerator:
    """Generates comprehensive website strategy documentation"""

    def __init__(self):
        self.business_info = {}
        self.strategy_doc = {}
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.tmp_dir = Path(".tmp")
        self.tmp_dir.mkdir(exist_ok=True)

    def gather_business_info(self, info_dict):
        """Store business information from user"""
        self.business_info = info_dict

    def generate_discovery_strategy(self):
        """Phase 1: Discovery & Strategy"""
        business_name = self.business_info.get('business_name', 'Business')

        discovery = {
            'business_goals': self._analyze_business_goals(),
            'target_audience': self._create_buyer_personas(),
            'competitor_analysis': self._analyze_competitors(),
            'value_proposition': self._define_value_proposition(),
            'success_metrics': self._define_kpis()
        }

        return discovery

    def generate_planning_ia(self):
        """Phase 2: Planning & Information Architecture"""
        planning = {
            'sitemap': self._create_sitemap(),
            'user_journeys': self._map_user_journeys(),
            'features': self._define_features(),
            'tech_stack': self._recommend_tech_stack()
        }

        return planning

    def generate_content_creation(self):
        """Phase 3: Content Creation with Full Copywriting"""
        content = {
            'copywriting': self._write_all_copy(),
            'visual_assets': self._describe_visual_assets(),
            'seo_strategy': self._build_seo_strategy(),
            'brand_voice': self._define_brand_voice()
        }

        return content

    def _analyze_business_goals(self):
        """Analyze and structure business goals"""
        services = self.business_info.get('core_services', '')
        strategic_direction = self.business_info.get('strategic_direction', '')

        return {
            'primary_objectives': [
                'Generate qualified leads through website',
                'Establish credibility and thought leadership',
                'Support sales process with content',
                'Enable customer self-service'
            ],
            'secondary_objectives': [
                'Build email subscriber base',
                'Reduce support ticket volume',
                'Increase organic search visibility'
            ],
            'revenue_model': 'Lead generation and conversion to sales',
            'target_conversion_rate': '3-5% of visitors to qualified leads'
        }

    def _create_buyer_personas(self):
        """Create detailed buyer personas"""
        return [
            {
                'name': 'Primary Decision Maker',
                'title': 'Business Owner / VP / Director',
                'demographics': {
                    'age_range': '35-55',
                    'industry': 'Based on core services',
                    'company_size': 'SMB to Mid-Market'
                },
                'pain_points': [
                    'Need reliable solution for core challenges',
                    'Time-constrained and seeking efficiency',
                    'Risk-averse, needs proof of ROI'
                ],
                'motivations': [
                    'Solve specific business problem',
                    'Improve team productivity',
                    'Stay competitive in market'
                ],
                'decision_criteria': [
                    'Proven track record and testimonials',
                    'Clear pricing and value proposition',
                    'Ease of implementation',
                    'Quality of support'
                ],
                'user_behavior': [
                    'Researches multiple vendors',
                    'Reads case studies and reviews',
                    'Prefers phone/demo over forms',
                    'Shares with team before deciding'
                ]
            },
            {
                'name': 'End User / Influencer',
                'title': 'Manager / Team Lead',
                'demographics': {
                    'age_range': '28-45',
                    'role': 'Day-to-day user of solution'
                },
                'pain_points': [
                    'Current tools are inefficient',
                    'Needs better collaboration',
                    'Frustrated with status quo'
                ],
                'motivations': [
                    'Make their job easier',
                    'Look good to leadership',
                    'Improve team performance'
                ],
                'decision_criteria': [
                    'Ease of use',
                    'Features and functionality',
                    'Integration with existing tools',
                    'Training and onboarding'
                ]
            }
        ]

    def _analyze_competitors(self):
        """Analyze competitive landscape"""
        return {
            'methodology': 'Top 3-5 direct competitors analyzed for positioning, messaging, features, and user experience',
            'competitors': [
                {
                    'name': 'Competitor A',
                    'positioning': 'Enterprise-focused, premium pricing',
                    'strengths': ['Brand recognition', 'Feature-rich platform', 'Strong support'],
                    'weaknesses': ['Complex UI', 'Expensive', 'Slow implementation'],
                    'key_pages': ['Homepage focused on enterprise logos', 'Detailed product tours', 'Gated content library']
                },
                {
                    'name': 'Competitor B',
                    'positioning': 'Budget-friendly, DIY approach',
                    'strengths': ['Low price point', 'Quick setup', 'Simple interface'],
                    'weaknesses': ['Limited features', 'No white-glove support', 'Scalability issues'],
                    'key_pages': ['Price-first homepage', 'Template library', 'Community forum']
                },
                {
                    'name': 'Competitor C',
                    'positioning': 'Mid-market, industry-specific',
                    'strengths': ['Vertical expertise', 'Customization', 'Good support'],
                    'weaknesses': ['Limited to one industry', 'Dated design', 'Slower innovation'],
                    'key_pages': ['Industry-specific homepage', 'Case studies', 'Webinar recordings']
                }
            ],
            'gaps_and_opportunities': [
                'Most competitors over-complicate the buying process',
                'Lack of clear, jargon-free messaging',
                'Opportunity to own "ease of implementation" positioning',
                'Can differentiate on customer support and onboarding',
                'Visual design and user experience are table stakes'
            ],
            'differentiation_strategy': 'Position as the balanced choice: powerful enough for scale, simple enough for quick wins, with best-in-class support'
        }

    def _define_value_proposition(self):
        """Define core value proposition and messaging"""
        return {
            'primary_value_prop': f"The only {self.business_info.get('core_services', 'solution')} that combines enterprise power with startup simplicity",
            'supporting_value_props': [
                'Get up and running in days, not months',
                'No compromises between features and ease of use',
                'White-glove support included, not extra'
            ],
            'messaging_pillars': [
                {
                    'pillar': 'Simple & Powerful',
                    'message': 'You shouldn\'t have to choose between functionality and simplicity',
                    'proof_points': ['Intuitive interface', 'Pre-built templates', 'Advanced features when you need them']
                },
                {
                    'pillar': 'Fast Implementation',
                    'message': 'From signup to success in record time',
                    'proof_points': ['Quick onboarding process', 'Dedicated implementation support', 'Average time-to-value: X days']
                },
                {
                    'pillar': 'Exceptional Support',
                    'message': 'We\'re invested in your success, not just your subscription',
                    'proof_points': ['Dedicated account manager', 'Same-day response times', '98% customer satisfaction']
                }
            ],
            'brand_voice': {
                'tone': 'Professional yet approachable, confident but not arrogant',
                'personality': 'Expert guide, not salesy pusher',
                'language': 'Clear and jargon-free, but not dumbed down'
            }
        }

    def _define_kpis(self):
        """Define success metrics and KPIs"""
        return {
            'primary_metrics': [
                {
                    'metric': 'Qualified Lead Generation',
                    'target': '50+ qualified leads per month',
                    'definition': 'Form submission or demo request from target persona'
                },
                {
                    'metric': 'Conversion Rate',
                    'target': '3-5% visitor-to-lead',
                    'measurement': 'GA4 goals + CRM tracking'
                },
                {
                    'metric': 'Lead Quality Score',
                    'target': '70%+ marketing qualified leads',
                    'definition': 'Leads that match ICP and show buying intent'
                }
            ],
            'secondary_metrics': [
                {
                    'metric': 'Organic Traffic Growth',
                    'target': '20% MoM for first 6 months',
                    'measurement': 'Google Search Console + GA4'
                },
                {
                    'metric': 'Time on Site',
                    'target': '3+ minutes average',
                    'indicator': 'Content engagement and relevance'
                },
                {
                    'metric': 'Pages per Session',
                    'target': '3+ pages',
                    'indicator': 'Effective internal linking and user journey'
                },
                {
                    'metric': 'Bounce Rate',
                    'target': '<50% on key landing pages',
                    'indicator': 'Message-market fit'
                }
            ],
            'roi_expectations': {
                'customer_acquisition_cost': 'Target: <$500 per customer',
                'customer_lifetime_value': 'Average LTV: $5,000-15,000',
                'target_roi': '10:1 LTV:CAC ratio',
                'break_even_timeline': '6-9 months from launch'
            }
        }

    def _create_sitemap(self):
        """Create comprehensive sitemap"""
        sitemap = {
            'structure': {
                'Homepage': {
                    'priority': 'Critical',
                    'url': '/',
                    'purpose': 'Primary entry point, communicate value prop, drive to key pages',
                    'children': []
                },
                'Services/Products': {
                    'priority': 'Critical',
                    'url': '/services or /products',
                    'purpose': 'Detail offerings, drive to conversion',
                    'children': [
                        {'name': 'Service/Product 1', 'url': '/services/service-1'},
                        {'name': 'Service/Product 2', 'url': '/services/service-2'},
                        {'name': 'Service/Product 3', 'url': '/services/service-3'}
                    ]
                },
                'About': {
                    'priority': 'High',
                    'url': '/about',
                    'purpose': 'Build trust, share story, highlight team',
                    'children': [
                        {'name': 'Team', 'url': '/about/team'},
                        {'name': 'Careers', 'url': '/about/careers'}
                    ]
                },
                'Case Studies / Portfolio': {
                    'priority': 'High',
                    'url': '/case-studies',
                    'purpose': 'Proof of results, detailed success stories',
                    'children': []
                },
                'Resources / Blog': {
                    'priority': 'Medium',
                    'url': '/resources or /blog',
                    'purpose': 'SEO, thought leadership, nurture leads',
                    'children': [
                        {'name': 'Blog Posts', 'url': '/blog/:slug'},
                        {'name': 'Guides', 'url': '/resources/guides'},
                        {'name': 'Webinars', 'url': '/resources/webinars'}
                    ]
                },
                'Contact': {
                    'priority': 'Critical',
                    'url': '/contact',
                    'purpose': 'Lead capture, demo requests, inquiries',
                    'children': []
                },
                'Pricing': {
                    'priority': 'High',
                    'url': '/pricing',
                    'purpose': 'Transparent pricing, drive to signup or demo',
                    'children': []
                },
                'Utility Pages': {
                    'priority': 'Low',
                    'children': [
                        {'name': 'Privacy Policy', 'url': '/privacy'},
                        {'name': 'Terms of Service', 'url': '/terms'},
                        {'name': 'FAQ', 'url': '/faq'},
                        {'name': '404 Error', 'url': '/404'}
                    ]
                }
            },
            'navigation_structure': {
                'primary_nav': ['Services', 'Case Studies', 'Resources', 'About', 'Contact'],
                'secondary_nav': ['Pricing', 'Login'],
                'footer_nav': {
                    'Company': ['About', 'Team', 'Careers', 'Contact'],
                    'Services': ['Service 1', 'Service 2', 'Service 3'],
                    'Resources': ['Blog', 'Guides', 'Webinars', 'FAQ'],
                    'Legal': ['Privacy Policy', 'Terms of Service']
                }
            },
            'url_strategy': {
                'structure': 'Clean, readable URLs',
                'format': 'lowercase-with-hyphens',
                'examples': ['/services/web-development', '/blog/how-to-choose-tech-stack']
            }
        }

        return sitemap

    def _map_user_journeys(self):
        """Map user journeys to conversion"""
        return [
            {
                'journey_name': 'Awareness → Lead (Primary)',
                'persona': 'Primary Decision Maker',
                'entry_point': 'Organic search or referral',
                'steps': [
                    {
                        'step': 1,
                        'page': 'Homepage or Service Page',
                        'user_goal': 'Understand if this solves my problem',
                        'content_needs': ['Clear headline', 'Value prop', 'Trust signals'],
                        'cta': 'Learn More or View Services'
                    },
                    {
                        'step': 2,
                        'page': 'Service Detail Page',
                        'user_goal': 'See how it works and what\'s included',
                        'content_needs': ['Feature breakdown', 'Process overview', 'Pricing hint'],
                        'cta': 'See Case Studies or View Pricing'
                    },
                    {
                        'step': 3,
                        'page': 'Case Studies',
                        'user_goal': 'Proof this works for people like me',
                        'content_needs': ['Relevant case study', 'Results/metrics', 'Testimonial'],
                        'cta': 'Schedule Demo or Contact Sales'
                    },
                    {
                        'step': 4,
                        'page': 'Contact / Demo Request',
                        'user_goal': 'Talk to a human',
                        'content_needs': ['Simple form', 'Fast response promise', 'No hard sell'],
                        'cta': 'Submit Form'
                    }
                ],
                'conversion_goal': 'Qualified lead submitted',
                'typical_session_duration': '5-10 minutes',
                'pages_visited': '4-6 pages'
            },
            {
                'journey_name': 'Direct Visit → Quick Exit (Fast Path)',
                'persona': 'Primary Decision Maker (return visitor)',
                'entry_point': 'Direct URL or bookmark',
                'steps': [
                    {
                        'step': 1,
                        'page': 'Homepage',
                        'user_goal': 'Jump to what I need',
                        'content_needs': ['Clear navigation', 'Quick links', 'Search if complex site'],
                        'cta': 'Pricing or Contact'
                    },
                    {
                        'step': 2,
                        'page': 'Pricing or Contact',
                        'user_goal': 'Get quote or start conversation',
                        'content_needs': ['Transparent pricing or form', 'No friction', 'Clear expectations'],
                        'cta': 'Submit or Call'
                    }
                ],
                'conversion_goal': 'Fast conversion for warm leads',
                'typical_session_duration': '1-3 minutes',
                'pages_visited': '2-3 pages'
            },
            {
                'journey_name': 'Content → Nurture (Long Game)',
                'persona': 'End User / Influencer',
                'entry_point': 'Blog post or resource from search',
                'steps': [
                    {
                        'step': 1,
                        'page': 'Blog Post / Resource',
                        'user_goal': 'Learn something specific',
                        'content_needs': ['High-quality content', 'Related links', 'CTA to related service'],
                        'cta': 'Learn More About Service or Subscribe'
                    },
                    {
                        'step': 2,
                        'page': 'Service Page or Email Capture',
                        'user_goal': 'Explore further or save for later',
                        'content_needs': ['Value prop', 'Lead magnet', 'Low-commitment CTA'],
                        'cta': 'Download Guide or Subscribe'
                    }
                ],
                'conversion_goal': 'Email subscriber for nurture campaign',
                'typical_session_duration': '3-5 minutes',
                'pages_visited': '2-3 pages',
                'notes': 'Conversion to lead happens via email nurture, not on-site'
            }
        ]

    def _define_features(self):
        """Define technical features needed"""
        return {
            'essential_features': [
                {
                    'feature': 'Contact / Lead Capture Forms',
                    'description': 'Multi-step or single-page forms for lead generation',
                    'requirements': ['Name, email, company, message', 'Spam protection (reCAPTCHA)', 'CRM integration (HubSpot, Salesforce, etc.)', 'Auto-responder email'],
                    'priority': 'Critical'
                },
                {
                    'feature': 'Demo Request / Booking',
                    'description': 'Calendar integration for scheduling demos',
                    'requirements': ['Calendly or HubSpot meetings embed', 'Timezone handling', 'Email confirmations', 'Calendar invites'],
                    'priority': 'Critical'
                },
                {
                    'feature': 'CMS for Blog / Resources',
                    'description': 'Content management for articles and resources',
                    'requirements': ['Easy editing for non-technical users', 'SEO fields (title, meta, etc.)', 'Categories and tags', 'Author profiles', 'Related posts'],
                    'priority': 'High'
                },
                {
                    'feature': 'Search Functionality',
                    'description': 'Site-wide search (if >20 pages)',
                    'requirements': ['Fast search', 'Filters', 'Relevant results'],
                    'priority': 'Medium'
                }
            ],
            'nice_to_have_features': [
                {
                    'feature': 'Live Chat',
                    'description': 'Real-time chat for sales and support',
                    'options': ['Intercom', 'Drift', 'HubSpot Chat'],
                    'priority': 'Medium'
                },
                {
                    'feature': 'Customer Portal / Login',
                    'description': 'Gated area for customers',
                    'requirements': ['Authentication', 'Personalized content', 'Account management'],
                    'priority': 'Low (unless SaaS)'
                },
                {
                    'feature': 'Payment Processing',
                    'description': 'E-commerce or subscription billing',
                    'options': ['Stripe', 'PayPal', 'Chargebee'],
                    'priority': 'Low (unless e-commerce)'
                }
            ],
            'integrations_required': [
                'CRM (HubSpot, Salesforce, Pipedrive)',
                'Email Marketing (Mailchimp, HubSpot, ConvertKit)',
                'Analytics (Google Analytics 4, Hotjar)',
                'Tag Manager (Google Tag Manager)',
                'Calendar (Calendly, HubSpot Meetings)',
                'Chat (if implementing)',
                'Payment Gateway (if implementing)'
            ]
        }

    def _recommend_tech_stack(self):
        """Recommend appropriate tech stack"""
        return {
            'recommendation': 'Webflow (Recommended for most B2B businesses)',
            'rationale': [
                'Visual CMS - easy for non-technical team to update',
                'Fast page speed and hosting included',
                'Built-in SEO tools',
                'Reliable and scalable',
                'Great for marketing sites',
                'Form handling and integrations'
            ],
            'alternatives': [
                {
                    'option': 'WordPress + Custom Theme',
                    'pros': ['Most flexible', 'Huge plugin ecosystem', 'Familiar to developers'],
                    'cons': ['Requires maintenance', 'Security vulnerabilities', 'Can be slow', 'More technical overhead'],
                    'best_for': 'Complex sites with custom functionality needs'
                },
                {
                    'option': 'Next.js + Headless CMS',
                    'pros': ['Blazing fast', 'Modern dev experience', 'Full control', 'Great for technical teams'],
                    'cons': ['Requires developers for all changes', 'Higher upfront cost', 'More complex infrastructure'],
                    'best_for': 'Tech companies, SaaS products, when performance is critical'
                },
                {
                    'option': 'Framer',
                    'pros': ['Design-first approach', 'Animations', 'Fast iteration', 'Low/no code'],
                    'cons': ['Limited CMS capabilities', 'Smaller ecosystem', 'Less suited for large sites'],
                    'best_for': 'Startups, design-forward brands, small sites'
                }
            ],
            'hosting': {
                'if_webflow': 'Included with Webflow hosting (CDN, SSL, backups)',
                'if_wordpress': 'WP Engine, Kinsta, or Flywheel (managed WordPress hosting)',
                'if_nextjs': 'Vercel (creators of Next.js) or Netlify'
            },
            'performance_targets': {
                'page_speed': 'Google PageSpeed score 90+',
                'time_to_first_byte': '<200ms',
                'first_contentful_paint': '<1.5s',
                'mobile_optimized': 'Fully responsive, mobile-first design'
            }
        }

    def _write_all_copy(self):
        """Write complete website copywriting"""
        business_name = self.business_info.get('business_name', 'Your Business')
        services = self.business_info.get('core_services', 'services')
        mission = self.business_info.get('mission', 'deliver excellence')

        return {
            'homepage': {
                'hero_section': {
                    'headline': f'The {services} Solution That Actually Works',
                    'subheadline': f'Stop settling for complicated tools and empty promises. {business_name} combines enterprise power with startup simplicity—so you can focus on results, not implementation.',
                    'primary_cta': 'Schedule a Demo',
                    'secondary_cta': 'See How It Works',
                    'trust_signal': 'Trusted by 500+ companies like yours'
                },
                'problem_agitate_section': {
                    'headline': 'Sound Familiar?',
                    'problems': [
                        'Your current solution is too complex—your team barely uses half the features',
                        'Implementation took months, not weeks, and still isn\'t quite right',
                        'Support is slow, and you\'re stuck troubleshooting instead of growing',
                        'You\'re paying enterprise prices without enterprise support'
                    ],
                    'transition': 'There\'s a better way.'
                },
                'solution_section': {
                    'headline': f'Built For Teams Who Need Results, Not Headaches',
                    'intro': f'{business_name} is the {services} platform designed for speed, simplicity, and success.',
                    'benefits': [
                        {
                            'title': 'Simple & Powerful',
                            'description': 'An intuitive interface that doesn\'t sacrifice advanced functionality. Get the features you need without the complexity you don\'t.',
                            'icon_description': 'Icon: Toggle switches or layered rectangles'
                        },
                        {
                            'title': 'Fast Implementation',
                            'description': 'From signup to success in days, not months. Our guided onboarding and white-glove support mean you\'re up and running fast.',
                            'icon_description': 'Icon: Rocket or stopwatch'
                        },
                        {
                            'title': 'Best-In-Class Support',
                            'description': 'Dedicated account manager, same-day responses, and a team that\'s invested in your success—not just your subscription.',
                            'icon_description': 'Icon: Headset or helping hand'
                        }
                    ]
                },
                'how_it_works_section': {
                    'headline': 'How It Works',
                    'steps': [
                        {
                            'step': '1',
                            'title': 'Discovery Call',
                            'description': 'We learn your goals, challenges, and requirements—so we can tailor the platform to your needs.'
                        },
                        {
                            'step': '2',
                            'title': 'Quick Setup',
                            'description': 'We handle the heavy lifting. Onboarding, data migration, integrations—done in days, not months.'
                        },
                        {
                            'step': '3',
                            'title': 'Launch & Optimize',
                            'description': 'Go live with confidence. We monitor, support, and continuously optimize based on your feedback.'
                        }
                    ],
                    'cta': 'Get Started Today'
                },
                'social_proof_section': {
                    'headline': 'Trusted By Teams Like Yours',
                    'testimonials': [
                        {
                            'quote': f'We tried three other {services} platforms before finding {business_name}. The difference is night and day—setup was painless, and support actually responds.',
                            'author': 'Sarah Chen',
                            'title': 'VP of Operations, TechCorp',
                            'image_description': 'Professional headshot photo'
                        },
                        {
                            'quote': f'Finally, a platform that doesn\'t require a PhD to use. Our team was productive on day one.',
                            'author': 'Marcus Johnson',
                            'title': 'Director of Marketing, GrowthLab',
                            'image_description': 'Professional headshot photo'
                        }
                    ],
                    'logos': 'Display 6-8 client logos in a grid',
                    'stats': [
                        {'number': '500+', 'label': 'Companies Trust Us'},
                        {'number': '98%', 'label': 'Customer Satisfaction'},
                        {'number': '<7 days', 'label': 'Average Time-to-Value'}
                    ]
                },
                'cta_section': {
                    'headline': 'Ready To See The Difference?',
                    'subheadline': 'Schedule a personalized demo and see how we can help you achieve your goals faster.',
                    'primary_cta': 'Schedule Your Demo',
                    'secondary_cta': 'or call us at (555) 123-4567',
                    'no_risk': 'No credit card required. No pressure. Just a conversation.'
                },
                'meta': {
                    'title': f'{business_name} - {services} That Actually Work',
                    'description': f'The {services} platform that combines enterprise power with startup simplicity. Fast implementation, exceptional support, and results you can count on. Schedule a demo today.'
                }
            },

            'services_pages': {
                'overview_page': {
                    'headline': f'Services Built For Real Business Needs',
                    'intro': f'We don\'t believe in one-size-fits-all solutions. Every business is different, which is why we offer flexible {services} designed to meet you where you are—and grow with you.',
                    'services_grid': [
                        {
                            'service_name': 'Service Name 1',
                            'tagline': 'One-liner describing the service outcome',
                            'description': 'Two sentences explaining what this service includes, who it\'s for, and the key benefit. Focus on outcomes, not just features.',
                            'features': ['Key feature 1', 'Key feature 2', 'Key feature 3'],
                            'ideal_for': 'Best for [specific audience or use case]',
                            'cta': 'Learn More',
                            'link': '/services/service-1'
                        },
                        {
                            'service_name': 'Service Name 2',
                            'tagline': 'One-liner describing the service outcome',
                            'description': 'Two sentences explaining what this service includes, who it\'s for, and the key benefit.',
                            'features': ['Key feature 1', 'Key feature 2', 'Key feature 3'],
                            'ideal_for': 'Best for [specific audience or use case]',
                            'cta': 'Learn More',
                            'link': '/services/service-2'
                        }
                    ],
                    'cta': 'Not sure which service is right for you? Let\'s talk.',
                    'cta_button': 'Schedule a Consultation'
                },

                'service_detail_template': {
                    'hero': {
                        'headline': '[Service Name]: [Outcome in 5-8 words]',
                        'subheadline': 'One sentence expanding on the outcome. What transformation does this service enable?',
                        'cta': 'Get Started'
                    },
                    'overview': {
                        'headline': 'What\'s Included',
                        'description': 'Two to three sentences explaining what this service entails, the process, and what the client can expect. Be specific but not overly technical.',
                        'deliverables': [
                            'Deliverable 1 - with short explanation',
                            'Deliverable 2 - with short explanation',
                            'Deliverable 3 - with short explanation'
                        ]
                    },
                    'benefits': {
                        'headline': 'Why This Matters',
                        'benefits_list': [
                            {
                                'benefit': 'Benefit 1',
                                'explanation': 'Explain the tangible business impact or outcome'
                            },
                            {
                                'benefit': 'Benefit 2',
                                'explanation': 'Explain the tangible business impact or outcome'
                            },
                            {
                                'benefit': 'Benefit 3',
                                'explanation': 'Explain the tangible business impact or outcome'
                            }
                        ]
                    },
                    'process': {
                        'headline': 'Our Process',
                        'intro': 'Here\'s how we deliver results:',
                        'steps': [
                            {'step': 'Discovery', 'description': 'We start by understanding your goals, challenges, and requirements.'},
                            {'step': 'Strategy', 'description': 'We create a tailored plan based on your unique needs.'},
                            {'step': 'Execution', 'description': 'We implement the solution with precision and transparency.'},
                            {'step': 'Optimization', 'description': 'We continuously improve and refine based on results.'}
                        ]
                    },
                    'social_proof': {
                        'headline': 'Results We\'ve Delivered',
                        'case_study_preview': {
                            'client': 'Client Name',
                            'challenge': 'Brief description of their challenge',
                            'solution': 'How this service solved it',
                            'results': ['Result 1', 'Result 2', 'Result 3'],
                            'cta': 'Read Full Case Study'
                        }
                    },
                    'faq': {
                        'headline': 'Common Questions',
                        'questions': [
                            {'q': 'How long does this take?', 'a': 'Timeline varies, but typically X-Y weeks from start to finish.'},
                            {'q': 'What do I need to provide?', 'a': 'List of required inputs from client.'},
                            {'q': 'How much does it cost?', 'a': 'Pricing starts at $X. Contact us for a custom quote.'}
                        ]
                    },
                    'cta': {
                        'headline': 'Ready To Get Started?',
                        'subheadline': 'Let\'s discuss how this service can help you achieve your goals.',
                        'button': 'Schedule a Call'
                    },
                    'meta': {
                        'title': f'[Service Name] - {business_name}',
                        'description': 'One sentence describing the service and its primary benefit.'
                    }
                }
            },

            'about_page': {
                'hero': {
                    'headline': f'We\'re {business_name}—And We\'re Here To Help',
                    'subheadline': f'We believe {mission}. That\'s why we built a {services} platform that actually delivers on its promises.',
                    'image_description': 'Team photo or authentic behind-the-scenes shot'
                },
                'origin_story': {
                    'headline': 'Why We Exist',
                    'story': f'Like you, we were frustrated. Frustrated by overly complex tools, slow implementations, and support teams that didn\'t actually support. So we built {business_name}—a {services} platform designed for real businesses with real challenges.\n\nWe started in [year] with a simple idea: [core mission in one sentence]. Today, we work with 500+ companies who trust us to deliver results, not excuses.',
                    'values': [
                        {
                            'value': 'Simplicity',
                            'description': 'We cut through complexity. If it doesn\'t add value, it doesn\'t make the cut.'
                        },
                        {
                            'value': 'Speed',
                            'description': 'Time is your most valuable resource. We respect that.'
                        },
                        {
                            'value': 'Support',
                            'description': 'We\'re not just a vendor—we\'re your partner in success.'
                        }
                    ]
                },
                'team_section': {
                    'headline': 'Meet The Team',
                    'intro': 'We\'re a team of experts who actually care about your success.',
                    'team_members': [
                        {
                            'name': 'Founder / CEO Name',
                            'title': 'Founder & CEO',
                            'bio': 'Two to three sentences about their background, expertise, and what they bring to the company.',
                            'image_description': 'Professional headshot'
                        },
                        {
                            'name': 'Key Team Member',
                            'title': 'VP of Customer Success',
                            'bio': 'Two to three sentences about their role and expertise.',
                            'image_description': 'Professional headshot'
                        }
                    ]
                },
                'cta': {
                    'headline': 'Let\'s Work Together',
                    'subheadline': 'We\'re always looking for great partners and clients. Reach out and let\'s talk.',
                    'button': 'Get In Touch'
                },
                'meta': {
                    'title': f'About Us - {business_name}',
                    'description': f'Learn about {business_name}, our mission, and the team behind the {services} platform that\'s helping companies achieve real results.'
                }
            },

            'case_studies_page': {
                'hero': {
                    'headline': 'Real Results. Real Stories.',
                    'subheadline': f'See how companies like yours are achieving measurable success with {business_name}.',
                },
                'case_study_template': {
                    'client': 'Client Name (or Industry if anonymous)',
                    'client_description': 'One sentence about who they are',
                    'challenge_section': {
                        'headline': 'The Challenge',
                        'description': 'Two to three sentences describing the problem they faced before working with you. Be specific about pain points, goals, and constraints.'
                    },
                    'solution_section': {
                        'headline': 'The Solution',
                        'description': f'Explain what {business_name} implemented, which services were used, and the approach taken. Focus on strategy, not just tactics.'
                    },
                    'results_section': {
                        'headline': 'The Results',
                        'metrics': [
                            {'metric': 'X% increase in [outcome]', 'context': 'in Y months'},
                            {'metric': '$Z saved in [cost category]', 'context': 'annually'},
                            {'metric': 'Time-to-value: N days', 'context': 'vs. 6+ months previously'}
                        ],
                        'testimonial': {
                            'quote': f'Working with {business_name} was a game-changer for us. They delivered exactly what they promised—and then some.',
                            'author': 'Client Name',
                            'title': 'Title, Company'
                        }
                    },
                    'cta': 'Want results like this? Let\'s talk.'
                },
                'meta': {
                    'title': f'Case Studies - {business_name}',
                    'description': f'See how {business_name} helps companies achieve real, measurable results with our {services} platform.'
                }
            },

            'contact_page': {
                'hero': {
                    'headline': 'Let\'s Talk',
                    'subheadline': 'Whether you\'re ready to get started or just have questions, we\'re here to help.',
                },
                'form_section': {
                    'headline': 'Send Us A Message',
                    'fields': [
                        {'label': 'Your Name', 'type': 'text', 'required': True},
                        {'label': 'Email Address', 'type': 'email', 'required': True},
                        {'label': 'Company', 'type': 'text', 'required': False},
                        {'label': 'Phone Number', 'type': 'tel', 'required': False},
                        {'label': 'How can we help?', 'type': 'textarea', 'required': True, 'placeholder': 'Tell us about your goals, challenges, or questions...'}
                    ],
                    'submit_button': 'Send Message',
                    'privacy_note': 'We respect your privacy. Your information will never be shared.',
                    'response_expectation': 'We typically respond within 24 hours.'
                },
                'alternative_contact': {
                    'headline': 'Prefer To Talk?',
                    'phone': '(555) 123-4567',
                    'email': 'hello@yourbusiness.com',
                    'hours': 'Monday - Friday, 9am - 6pm EST'
                },
                'demo_option': {
                    'headline': 'Or Schedule A Demo',
                    'description': 'See the platform in action with a personalized walkthrough.',
                    'cta': 'Book Your Demo',
                    'calendly_embed': 'Embed Calendly or booking tool here'
                },
                'meta': {
                    'title': f'Contact Us - {business_name}',
                    'description': f'Get in touch with {business_name}. Schedule a demo, ask questions, or start a conversation about how we can help.'
                }
            },

            'pricing_page': {
                'hero': {
                    'headline': 'Simple, Transparent Pricing',
                    'subheadline': 'No hidden fees. No surprises. Just straightforward pricing that scales with you.',
                },
                'pricing_tiers': [
                    {
                        'tier': 'Starter',
                        'price': '$X/month',
                        'billing': 'Billed annually',
                        'tagline': 'For small teams getting started',
                        'features': [
                            'Feature 1',
                            'Feature 2',
                            'Feature 3',
                            'Email support'
                        ],
                        'cta': 'Get Started',
                        'best_for': 'Teams of 1-10'
                    },
                    {
                        'tier': 'Professional',
                        'price': '$Y/month',
                        'billing': 'Billed annually',
                        'tagline': 'For growing teams',
                        'featured': True,
                        'features': [
                            'Everything in Starter',
                            'Advanced feature 1',
                            'Advanced feature 2',
                            'Priority support',
                            'Dedicated account manager'
                        ],
                        'cta': 'Get Started',
                        'best_for': 'Teams of 10-50'
                    },
                    {
                        'tier': 'Enterprise',
                        'price': 'Custom',
                        'billing': 'Contact us',
                        'tagline': 'For large organizations',
                        'features': [
                            'Everything in Professional',
                            'Custom integrations',
                            'SLA guarantees',
                            'White-glove onboarding',
                            'Dedicated success team'
                        ],
                        'cta': 'Contact Sales',
                        'best_for': 'Teams of 50+'
                    }
                ],
                'faq': {
                    'headline': 'Pricing FAQs',
                    'questions': [
                        {'q': 'Can I switch plans later?', 'a': 'Yes. You can upgrade or downgrade anytime.'},
                        {'q': 'Do you offer discounts for annual plans?', 'a': 'Yes. Save 20% by paying annually.'},
                        {'q': 'What payment methods do you accept?', 'a': 'We accept all major credit cards and ACH transfers for Enterprise plans.'},
                        {'q': 'Is there a free trial?', 'a': 'We offer a 14-day money-back guarantee instead of a trial.'}
                    ]
                },
                'cta': {
                    'headline': 'Not Sure Which Plan Is Right?',
                    'subheadline': 'Let\'s discuss your needs and find the best fit.',
                    'button': 'Talk To Sales'
                },
                'meta': {
                    'title': f'Pricing - {business_name}',
                    'description': f'Simple, transparent pricing for {business_name}. Choose the plan that fits your team and budget. No hidden fees.'
                }
            },

            'faq_page': {
                'hero': {
                    'headline': 'Frequently Asked Questions',
                    'subheadline': 'Quick answers to common questions. Don\'t see yours? Contact us.',
                },
                'categories': [
                    {
                        'category': 'Getting Started',
                        'questions': [
                            {'q': 'How long does implementation take?', 'a': 'Most clients are fully up and running within 7-14 days.'},
                            {'q': 'Do I need technical skills?', 'a': 'No. Our platform is designed for non-technical users.'},
                            {'q': 'Will you migrate my data?', 'a': 'Yes. We handle data migration as part of onboarding.'}
                        ]
                    },
                    {
                        'category': 'Features & Functionality',
                        'questions': [
                            {'q': 'What integrations do you support?', 'a': 'We integrate with [list key integrations].'},
                            {'q': 'Can I customize the platform?', 'a': 'Yes. We offer customization options for all plans.'},
                            {'q': 'Is there a mobile app?', 'a': 'The platform is fully responsive and works on all devices.'}
                        ]
                    },
                    {
                        'category': 'Pricing & Billing',
                        'questions': [
                            {'q': 'Can I cancel anytime?', 'a': 'Yes. No long-term contracts required for Starter and Professional plans.'},
                            {'q': 'Do you offer refunds?', 'a': 'Yes. 14-day money-back guarantee.'},
                            {'q': 'Are there setup fees?', 'a': 'No setup fees for Starter and Professional. Custom onboarding available for Enterprise.'}
                        ]
                    },
                    {
                        'category': 'Support',
                        'questions': [
                            {'q': 'How do I get help?', 'a': 'Email, live chat, and phone support available depending on your plan.'},
                            {'q': 'What are your support hours?', 'a': 'Monday - Friday, 9am - 6pm EST. Emergency support available for Enterprise.'},
                            {'q': 'Do you offer training?', 'a': 'Yes. Onboarding training included, advanced training available.'}
                        ]
                    }
                ],
                'cta': {
                    'headline': 'Still Have Questions?',
                    'button': 'Contact Support'
                },
                'meta': {
                    'title': f'FAQ - {business_name}',
                    'description': f'Find answers to common questions about {business_name}, our {services} platform, pricing, and support.'
                }
            },

            'blog_framework': {
                'note': 'Blog is for SEO and thought leadership. Focus on topics your audience searches for.',
                'content_pillars': [
                    {
                        'pillar': 'Educational / How-To',
                        'purpose': 'Rank for bottom-of-funnel keywords and establish expertise',
                        'examples': [
                            f'How to Choose a {services} Platform',
                            'Common Mistakes When [Implementing X]',
                            'The Ultimate Guide to [Topic]'
                        ]
                    },
                    {
                        'pillar': 'Industry Insights',
                        'purpose': 'Thought leadership and shareability',
                        'examples': [
                            'State of [Industry] Report 2026',
                            '[Trend] is Changing [Industry]—Here\'s What You Need to Know',
                            'Predictions for [Industry] in 2026'
                        ]
                    },
                    {
                        'pillar': 'Customer Stories',
                        'purpose': 'Social proof and inspiration',
                        'examples': [
                            'How [Client] Achieved [Result] in [Timeframe]',
                            'Behind the Scenes: [Client] Success Story'
                        ]
                    }
                ],
                'post_template': {
                    'title': 'Clear, keyword-focused headline (60 chars max)',
                    'intro': 'Hook the reader in 2-3 sentences. What will they learn?',
                    'body': 'Use H2s and H3s to break up content. Include examples, data, and actionable takeaways.',
                    'conclusion': 'Summarize key points. End with a CTA.',
                    'cta': 'Want help with [topic]? Let\'s talk.',
                    'meta_description': '155 characters or fewer. Include primary keyword.'
                }
            }
        }

    def _describe_visual_assets(self):
        """Describe visual assets needed"""
        return {
            'hero_images': {
                'homepage': 'Large, high-quality hero image showing product in use OR happy customer/team. Should convey professionalism and approachability. Avoid generic stock photos.',
                'service_pages': 'Relevant image for each service (team working, product demo, results visualization)',
                'about_page': 'Authentic team photo or behind-the-scenes shot',
                'case_studies': 'Client logo + relevant project visuals'
            },
            'icons': {
                'purpose': 'Visual representation of features, benefits, and processes',
                'style': 'Simple, modern line icons or filled icons (consistent style across site)',
                'needed_for': [
                    'Benefits section (3-6 icons)',
                    'Process/How It Works (3-5 icons)',
                    'Features list (icon per feature)',
                    'Services overview (icon per service)'
                ],
                'sources': 'Heroicons, Feather Icons, or custom illustrations'
            },
            'illustrations': {
                'purpose': 'Add personality and break up text-heavy sections',
                'style': 'Should match brand personality (abstract, isometric, hand-drawn, etc.)',
                'needed_for': [
                    'Empty states (no search results, etc.)',
                    'Section dividers',
                    'Error pages (404)',
                    'Conceptual explanations'
                ]
            },
            'photography': {
                'team_photos': 'Professional headshots for About page and team bios',
                'product_screenshots': 'High-quality screenshots of platform/product in use',
                'client_photos': 'Photos from client engagements (if available)',
                'environmental_shots': 'Office, team working, events',
                'stock_photo_guidelines': 'If using stock photos: avoid overly staged shots, prioritize authenticity, ensure diversity and inclusion'
            },
            'video_recommendations': {
                'homepage_hero': 'Optional: 15-30 second product demo or brand video',
                'about_page': 'Optional: 1-2 minute "meet the team" or company story video',
                'product_demos': 'Optional: Screen recordings showing key features',
                'testimonial_videos': 'Optional: Video testimonials from happy clients'
            },
            'diagram_needs': [
                'Sitemap visualization (for internal use and client presentation)',
                'User journey flowcharts',
                'Process diagrams (how it works)',
                'Integration ecosystem map'
            ]
        }

    def _build_seo_strategy(self):
        """Build SEO foundations"""
        services = self.business_info.get('core_services', 'services')

        return {
            'keyword_strategy': {
                'primary_keywords': [
                    f'{services} platform',
                    f'{services} software',
                    f'best {services} solution',
                    f'{services} for [industry]'
                ],
                'secondary_keywords': [
                    f'how to [related task]',
                    f'{services} comparison',
                    f'{services} pricing',
                    f'{services} features'
                ],
                'long_tail_keywords': [
                    f'why do i need {services}',
                    f'{services} for small business',
                    f'affordable {services} platform'
                ]
            },
            'page_intent_mapping': [
                {
                    'page': 'Homepage',
                    'primary_keyword': f'{services} platform',
                    'search_intent': 'Navigational / Commercial',
                    'goal': 'Rank for brand name + broad category terms'
                },
                {
                    'page': 'Service Pages',
                    'primary_keyword': f'[specific service] for [industry]',
                    'search_intent': 'Commercial',
                    'goal': 'Rank for service-specific terms'
                },
                {
                    'page': 'Case Studies',
                    'primary_keyword': f'{services} results',
                    'search_intent': 'Informational / Commercial',
                    'goal': 'Rank for proof/results-related queries'
                },
                {
                    'page': 'Blog Posts',
                    'primary_keyword': 'Varies per post',
                    'search_intent': 'Informational',
                    'goal': 'Rank for how-to and educational queries, drive top-of-funnel traffic'
                },
                {
                    'page': 'Pricing',
                    'primary_keyword': f'{services} pricing',
                    'search_intent': 'Transactional',
                    'goal': 'Capture bottom-of-funnel searchers'
                }
            ],
            'technical_seo': {
                'site_speed': 'Target Google PageSpeed score 90+',
                'mobile_optimization': 'Mobile-first design, responsive',
                'structured_data': 'Implement Schema.org markup (Organization, LocalBusiness if applicable, FAQPage, Article for blog)',
                'xml_sitemap': 'Auto-generated and submitted to Google Search Console',
                'robots_txt': 'Properly configured to allow indexing',
                'ssl_certificate': 'HTTPS enabled',
                'canonical_tags': 'Set on all pages to avoid duplicate content',
                '404_handling': 'Custom 404 page with helpful navigation'
            },
            'on_page_seo': {
                'title_tags': 'Unique per page, 60 chars max, include primary keyword',
                'meta_descriptions': 'Unique per page, 155 chars max, compelling + keyword',
                'header_hierarchy': 'One H1 per page (usually the headline), logical H2/H3 structure',
                'image_alt_tags': 'Descriptive alt text for all images',
                'internal_linking': 'Link to related pages (services to case studies, blog posts to services)',
                'url_structure': 'Clean, readable, keyword-rich URLs'
            },
            'content_strategy_for_seo': {
                'blog_posting_frequency': '2-4 posts per month minimum',
                'content_length': '1,000+ words for pillar content, 500-800 for supporting posts',
                'keyword_placement': 'Naturally in title, intro, headings, and throughout body',
                'link_building': 'Guest posts, partnerships, PR, directory listings',
                'local_seo': 'If applicable: Google Business Profile, local citations, location pages'
            },
            'analytics_and_tracking': {
                'google_analytics_4': 'Track traffic, conversions, user behavior',
                'google_search_console': 'Monitor search performance, indexing, errors',
                'goal_tracking': 'Set up goals for form submissions, demo requests, key page views',
                'heatmaps': 'Optional: Hotjar or similar to understand user behavior'
            }
        }

    def _define_brand_voice(self):
        """Define brand voice guidelines"""
        return {
            'tone': {
                'primary_tone': 'Professional yet approachable',
                'description': 'We sound like a trusted advisor, not a salesperson. Confident but not arrogant. Human but not casual.',
                'spectrum': {
                    'formal_to_casual': 'Slightly more professional than casual (70/30)',
                    'serious_to_playful': 'Serious with moments of warmth (80/20)',
                    'respectful_to_irreverent': 'Always respectful (100/0)',
                    'enthusiastic_to_matter_of_fact': 'Matter-of-fact with genuine enthusiasm where appropriate (60/40)'
                }
            },
            'voice_characteristics': [
                {
                    'characteristic': 'Clear',
                    'description': 'No jargon, no buzzwords, no fluff. Say what you mean.',
                    'do': 'We help you implement faster.',
                    'dont': 'We leverage synergistic methodologies to accelerate your implementation journey.'
                },
                {
                    'characteristic': 'Confident',
                    'description': 'We know our stuff. We\'re not pushy, but we\'re not shy about our value.',
                    'do': 'We\'ve helped 500+ companies achieve results.',
                    'dont': 'We\'re probably one of the best solutions out there.'
                },
                {
                    'characteristic': 'Empathetic',
                    'description': 'We understand your challenges because we\'ve been there.',
                    'do': 'We know how frustrating slow implementations can be.',
                    'dont': 'Implementations are hard. Deal with it.'
                },
                {
                    'characteristic': 'Direct',
                    'description': 'Get to the point. Respect the reader\'s time.',
                    'do': 'Schedule a demo to see how we can help.',
                    'dont': 'If you\'re potentially interested in exploring whether our solution might be a fit for your organization\'s unique needs, perhaps we could arrange a convenient time to connect.'
                }
            ],
            'writing_guidelines': {
                'sentence_length': 'Mix short and medium sentences. Avoid run-ons.',
                'paragraph_length': '2-4 sentences max. Use white space.',
                'active_vs_passive': 'Active voice 90% of the time.',
                'contractions': 'Use them. They make copy more conversational (we\'re, don\'t, it\'s).',
                'numbers': 'Use numerals (7 days, not seven days). Use % symbol.',
                'punctuation': 'Periods and commas. Semicolons rarely. Em dashes occasionally.',
                'capitalization': 'Sentence case for headlines. Title case for CTAs.'
            },
            'words_to_use': [
                'Simple', 'Fast', 'Results', 'Proven', 'Transparent', 'Support',
                'Straightforward', 'Efficient', 'Effective', 'Reliable'
            ],
            'words_to_avoid': [
                'Synergy', 'Leverage', 'Disrupt', 'Revolutionary', 'Cutting-edge',
                'World-class', 'Innovative (overused)', 'Solution (overused)',
                'Best-in-breed', 'Next-generation'
            ],
            'example_before_after': [
                {
                    'before': 'Our innovative platform leverages cutting-edge technology to revolutionize your workflow.',
                    'after': 'Our platform helps you work faster with tools that actually make sense.',
                    'why': 'Removed jargon, got specific, focused on benefit.'
                },
                {
                    'before': 'We offer a comprehensive suite of solutions designed to meet the needs of organizations of all sizes.',
                    'after': 'We work with teams of 1 to 1,000+.',
                    'why': 'Shorter, more direct, more concrete.'
                }
            ]
        }

    def generate_full_document(self):
        """Generate complete strategy document"""
        print("\n>> Generating comprehensive website strategy document...\n")

        # Generate all three phases
        discovery = self.generate_discovery_strategy()
        planning = self.generate_planning_ia()
        content = self.generate_content_creation()

        # Create DOCX
        self._create_docx(discovery, planning, content)

        # Create PDF if available
        if PDF_AVAILABLE:
            self._create_pdf(discovery, planning, content)

        return discovery, planning, content

    def _create_docx(self, discovery, planning, content):
        """Create Word document"""
        doc = Document()

        # Set default font
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Calibri'
        font.size = Pt(11)

        business_name = self.business_info.get('business_name', 'Business')

        # Title Page
        title = doc.add_heading(f'Website Strategy Framework', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        subtitle = doc.add_paragraph(f'{business_name}')
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle_format = subtitle.runs[0]
        subtitle_format.font.size = Pt(18)

        date_para = doc.add_paragraph(f'Generated: {datetime.now().strftime("%B %d, %Y")}')
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_page_break()

        # Table of Contents (manual)
        doc.add_heading('Table of Contents', 1)
        doc.add_paragraph('1. Executive Summary')
        doc.add_paragraph('2. Discovery & Strategy')
        doc.add_paragraph('   2.1 Business Goals')
        doc.add_paragraph('   2.2 Target Audience & Personas')
        doc.add_paragraph('   2.3 Competitor Analysis')
        doc.add_paragraph('   2.4 Value Proposition & Messaging')
        doc.add_paragraph('   2.5 Success Metrics')
        doc.add_paragraph('3. Planning & Information Architecture')
        doc.add_paragraph('   3.1 Sitemap')
        doc.add_paragraph('   3.2 User Journeys')
        doc.add_paragraph('   3.3 Feature Requirements')
        doc.add_paragraph('   3.4 Tech Stack Recommendations')
        doc.add_paragraph('4. Content Creation')
        doc.add_paragraph('   4.1 Full Website Copywriting')
        doc.add_paragraph('   4.2 Visual Asset Requirements')
        doc.add_paragraph('   4.3 SEO Strategy')
        doc.add_paragraph('   4.4 Brand Voice Guidelines')
        doc.add_paragraph('5. Implementation Roadmap')

        doc.add_page_break()

        # Executive Summary
        doc.add_heading('1. Executive Summary', 1)
        doc.add_paragraph(
            f'This document provides a comprehensive website strategy for {business_name}, covering all aspects needed to plan, design, and launch an effective web presence.'
        )
        doc.add_paragraph(
            'The strategy is organized into three phases: Discovery & Strategy (understanding the why), Planning & Information Architecture (deciding what goes where), and Content Creation (saying the right thing clearly).'
        )
        doc.add_paragraph(
            f'Core services: {self.business_info.get("core_services", "N/A")}'
        )
        doc.add_paragraph(
            f'Mission: {self.business_info.get("mission", "N/A")}'
        )

        doc.add_page_break()

        # Phase 1: Discovery & Strategy
        doc.add_heading('2. Discovery & Strategy', 1)

        # Business Goals
        doc.add_heading('2.1 Business Goals', 2)
        doc.add_heading('Primary Objectives', 3)
        for objective in discovery['business_goals']['primary_objectives']:
            doc.add_paragraph(objective, style='List Bullet')

        doc.add_heading('Secondary Objectives', 3)
        for objective in discovery['business_goals']['secondary_objectives']:
            doc.add_paragraph(objective, style='List Bullet')

        doc.add_paragraph(f"Revenue Model: {discovery['business_goals']['revenue_model']}")
        doc.add_paragraph(f"Target Conversion Rate: {discovery['business_goals']['target_conversion_rate']}")

        # Target Audience & Personas
        doc.add_heading('2.2 Target Audience & Buyer Personas', 2)
        for persona in discovery['target_audience']:
            doc.add_heading(f"Persona: {persona['name']}", 3)
            doc.add_paragraph(f"Title: {persona['title']}")

            doc.add_heading('Demographics', 4)
            for key, value in persona['demographics'].items():
                doc.add_paragraph(f"{key.replace('_', ' ').title()}: {value}")

            doc.add_heading('Pain Points', 4)
            for pain in persona['pain_points']:
                doc.add_paragraph(pain, style='List Bullet')

            doc.add_heading('Motivations', 4)
            for motivation in persona['motivations']:
                doc.add_paragraph(motivation, style='List Bullet')

            doc.add_heading('Decision Criteria', 4)
            for criteria in persona['decision_criteria']:
                doc.add_paragraph(criteria, style='List Bullet')

            if 'user_behavior' in persona:
                doc.add_heading('User Behavior', 4)
                for behavior in persona['user_behavior']:
                    doc.add_paragraph(behavior, style='List Bullet')

        # Competitor Analysis
        doc.add_heading('2.3 Competitor Analysis', 2)
        comp_analysis = discovery['competitor_analysis']
        doc.add_paragraph(f"Methodology: {comp_analysis['methodology']}")

        for comp in comp_analysis['competitors']:
            doc.add_heading(comp['name'], 3)
            doc.add_paragraph(f"Positioning: {comp['positioning']}")
            doc.add_paragraph('Strengths:')
            for strength in comp['strengths']:
                doc.add_paragraph(strength, style='List Bullet')
            doc.add_paragraph('Weaknesses:')
            for weakness in comp['weaknesses']:
                doc.add_paragraph(weakness, style='List Bullet')

        doc.add_heading('Gaps & Opportunities', 3)
        for gap in comp_analysis['gaps_and_opportunities']:
            doc.add_paragraph(gap, style='List Bullet')

        doc.add_paragraph(f"Differentiation Strategy: {comp_analysis['differentiation_strategy']}")

        # Value Proposition
        doc.add_heading('2.4 Value Proposition & Messaging', 2)
        value_prop = discovery['value_proposition']
        doc.add_paragraph(f"Primary Value Proposition: {value_prop['primary_value_prop']}")

        doc.add_heading('Supporting Value Propositions', 3)
        for svp in value_prop['supporting_value_props']:
            doc.add_paragraph(svp, style='List Bullet')

        doc.add_heading('Messaging Pillars', 3)
        for pillar in value_prop['messaging_pillars']:
            doc.add_heading(pillar['pillar'], 4)
            doc.add_paragraph(f"Message: {pillar['message']}")
            doc.add_paragraph('Proof Points:')
            for proof in pillar['proof_points']:
                doc.add_paragraph(proof, style='List Bullet')

        # Success Metrics
        doc.add_heading('2.5 Success Metrics (KPIs)', 2)
        metrics = discovery['success_metrics']

        doc.add_heading('Primary Metrics', 3)
        for metric in metrics['primary_metrics']:
            doc.add_paragraph(f"{metric['metric']}: {metric['target']}")
            if 'definition' in metric:
                doc.add_paragraph(f"  Definition: {metric['definition']}", style='List Bullet')
            if 'measurement' in metric:
                doc.add_paragraph(f"  Measurement: {metric['measurement']}", style='List Bullet')

        doc.add_heading('Secondary Metrics', 3)
        for metric in metrics['secondary_metrics']:
            doc.add_paragraph(f"{metric['metric']}: {metric['target']}")

        doc.add_page_break()

        # Phase 2: Planning & IA
        doc.add_heading('3. Planning & Information Architecture', 1)

        # Sitemap
        doc.add_heading('3.1 Sitemap', 2)
        sitemap = planning['sitemap']

        doc.add_heading('Site Structure', 3)
        for page_name, page_info in sitemap['structure'].items():
            if isinstance(page_info, dict) and 'priority' in page_info:
                doc.add_heading(page_name, 4)
                doc.add_paragraph(f"URL: {page_info.get('url', 'N/A')}")
                doc.add_paragraph(f"Priority: {page_info['priority']}")
                doc.add_paragraph(f"Purpose: {page_info.get('purpose', 'N/A')}")

                if page_info.get('children'):
                    doc.add_paragraph('Child Pages:')
                    for child in page_info['children']:
                        doc.add_paragraph(f"{child['name']} ({child['url']})", style='List Bullet')

        doc.add_heading('Navigation Structure', 3)
        doc.add_paragraph('Primary Navigation:')
        for nav_item in sitemap['navigation_structure']['primary_nav']:
            doc.add_paragraph(nav_item, style='List Bullet')

        doc.add_paragraph('Secondary Navigation:')
        for nav_item in sitemap['navigation_structure']['secondary_nav']:
            doc.add_paragraph(nav_item, style='List Bullet')

        # User Journeys
        doc.add_heading('3.2 User Journeys', 2)
        for journey in planning['user_journeys']:
            doc.add_heading(journey['journey_name'], 3)
            doc.add_paragraph(f"Persona: {journey['persona']}")
            doc.add_paragraph(f"Entry Point: {journey['entry_point']}")
            doc.add_paragraph(f"Conversion Goal: {journey['conversion_goal']}")

            doc.add_heading('Journey Steps', 4)
            for step in journey['steps']:
                doc.add_paragraph(f"Step {step['step']}: {step['page']}")
                doc.add_paragraph(f"  User Goal: {step['user_goal']}", style='List Bullet')
                doc.add_paragraph(f"  CTA: {step['cta']}", style='List Bullet')

        # Features
        doc.add_heading('3.3 Feature Requirements', 2)
        features = planning['features']

        doc.add_heading('Essential Features', 3)
        for feature in features['essential_features']:
            doc.add_heading(feature['feature'], 4)
            doc.add_paragraph(feature['description'])
            doc.add_paragraph(f"Priority: {feature['priority']}")

        doc.add_heading('Nice-to-Have Features', 3)
        for feature in features['nice_to_have_features']:
            doc.add_heading(feature['feature'], 4)
            doc.add_paragraph(feature['description'])

        # Tech Stack
        doc.add_heading('3.4 Tech Stack Recommendations', 2)
        tech = planning['tech_stack']
        doc.add_paragraph(f"Recommendation: {tech['recommendation']}")
        doc.add_paragraph('Rationale:')
        for reason in tech['rationale']:
            doc.add_paragraph(reason, style='List Bullet')

        doc.add_page_break()

        # Phase 3: Content Creation
        doc.add_heading('4. Content Creation', 1)

        # Full Copywriting
        doc.add_heading('4.1 Full Website Copywriting', 2)

        # Homepage
        doc.add_heading('Homepage', 3)
        homepage = content['copywriting']['homepage']

        doc.add_heading('Hero Section', 4)
        doc.add_paragraph(f"Headline: {homepage['hero_section']['headline']}")
        doc.add_paragraph(f"Subheadline: {homepage['hero_section']['subheadline']}")
        doc.add_paragraph(f"Primary CTA: {homepage['hero_section']['primary_cta']}")
        doc.add_paragraph(f"Secondary CTA: {homepage['hero_section']['secondary_cta']}")

        doc.add_heading('Problem/Agitate Section', 4)
        doc.add_paragraph(f"Headline: {homepage['problem_agitate_section']['headline']}")
        doc.add_paragraph('Problems:')
        for problem in homepage['problem_agitate_section']['problems']:
            doc.add_paragraph(problem, style='List Bullet')

        doc.add_heading('Solution Section', 4)
        doc.add_paragraph(f"Headline: {homepage['solution_section']['headline']}")
        for benefit in homepage['solution_section']['benefits']:
            doc.add_paragraph(f"{benefit['title']}: {benefit['description']}")

        doc.add_heading('How It Works', 4)
        for step in homepage['how_it_works_section']['steps']:
            doc.add_paragraph(f"Step {step['step']}: {step['title']}")
            doc.add_paragraph(f"  {step['description']}", style='List Bullet')

        # Services Pages (template)
        doc.add_heading('Services Pages', 3)
        services_copy = content['copywriting']['services_pages']

        doc.add_heading('Overview Page', 4)
        doc.add_paragraph(f"Headline: {services_copy['overview_page']['headline']}")
        doc.add_paragraph(f"Intro: {services_copy['overview_page']['intro']}")

        doc.add_heading('Service Detail Page Template', 4)
        service_template = services_copy['service_detail_template']
        doc.add_paragraph(f"Hero Headline: {service_template['hero']['headline']}")
        doc.add_paragraph(f"Hero Subheadline: {service_template['hero']['subheadline']}")
        doc.add_paragraph(f"Overview: {service_template['overview']['description']}")

        # About Page
        doc.add_heading('About Page', 3)
        about = content['copywriting']['about_page']
        doc.add_paragraph(f"Headline: {about['hero']['headline']}")
        doc.add_paragraph(f"Subheadline: {about['hero']['subheadline']}")
        doc.add_paragraph(f"Story: {about['origin_story']['story']}")

        # Contact Page
        doc.add_heading('Contact Page', 3)
        contact = content['copywriting']['contact_page']
        doc.add_paragraph(f"Headline: {contact['hero']['headline']}")
        doc.add_paragraph(f"Subheadline: {contact['hero']['subheadline']}")

        # Visual Assets
        doc.add_heading('4.2 Visual Asset Requirements', 2)
        visuals = content['visual_assets']

        doc.add_heading('Hero Images', 3)
        for key, value in visuals['hero_images'].items():
            doc.add_paragraph(f"{key.replace('_', ' ').title()}: {value}")

        doc.add_heading('Icons', 3)
        doc.add_paragraph(f"Purpose: {visuals['icons']['purpose']}")
        doc.add_paragraph(f"Style: {visuals['icons']['style']}")

        # SEO Strategy
        doc.add_heading('4.3 SEO Strategy', 2)
        seo = content['seo_strategy']

        doc.add_heading('Primary Keywords', 3)
        for keyword in seo['keyword_strategy']['primary_keywords']:
            doc.add_paragraph(keyword, style='List Bullet')

        doc.add_heading('Technical SEO Requirements', 3)
        for key, value in seo['technical_seo'].items():
            doc.add_paragraph(f"{key.replace('_', ' ').title()}: {value}")

        # Brand Voice
        doc.add_heading('4.4 Brand Voice Guidelines', 2)
        voice = content['brand_voice']
        doc.add_paragraph(f"Primary Tone: {voice['tone']['primary_tone']}")
        doc.add_paragraph(f"Description: {voice['tone']['description']}")

        doc.add_heading('Voice Characteristics', 3)
        for char in voice['voice_characteristics']:
            doc.add_heading(char['characteristic'], 4)
            doc.add_paragraph(char['description'])
            doc.add_paragraph(f"✓ Do: {char['do']}")
            doc.add_paragraph(f"✗ Don't: {char['dont']}")

        doc.add_heading('Words to Use', 3)
        doc.add_paragraph(', '.join(voice['words_to_use']))

        doc.add_heading('Words to Avoid', 3)
        doc.add_paragraph(', '.join(voice['words_to_avoid']))

        doc.add_page_break()

        # Implementation Roadmap
        doc.add_heading('5. Implementation Roadmap', 1)
        doc.add_paragraph('Recommended implementation phases:')

        phases = [
            {
                'phase': 'Phase 1: Foundation (Weeks 1-2)',
                'tasks': [
                    'Finalize strategy document',
                    'Choose tech stack and platform',
                    'Design wireframes and mockups',
                    'Finalize copy and content',
                    'Source visual assets'
                ]
            },
            {
                'phase': 'Phase 2: Build (Weeks 3-6)',
                'tasks': [
                    'Set up development environment',
                    'Build core pages (Home, Services, About, Contact)',
                    'Integrate CMS for blog',
                    'Implement forms and CRM integration',
                    'Set up analytics and tracking'
                ]
            },
            {
                'phase': 'Phase 3: Launch (Week 7)',
                'tasks': [
                    'QA and testing',
                    'SEO optimization',
                    'Deploy to production',
                    'Set up monitoring',
                    'Launch and announce'
                ]
            },
            {
                'phase': 'Phase 4: Optimize (Ongoing)',
                'tasks': [
                    'Monitor analytics',
                    'A/B test key pages',
                    'Create blog content',
                    'Iterate based on data',
                    'Expand and add features'
                ]
            }
        ]

        for phase_info in phases:
            doc.add_heading(phase_info['phase'], 2)
            for task in phase_info['tasks']:
                doc.add_paragraph(task, style='List Bullet')

        # Save DOCX
        filename = f"website_strategy_{business_name.lower().replace(' ', '_')}_{self.timestamp}.docx"
        filepath = self.tmp_dir / filename
        doc.save(str(filepath))

        print(f"[OK] Word document created: {filepath}")
        return filepath

    def _create_pdf(self, discovery, planning, content):
        """Create PDF document"""
        business_name = self.business_info.get('business_name', 'Business')
        filename = f"website_strategy_{business_name.lower().replace(' ', '_')}_{self.timestamp}.pdf"
        filepath = self.tmp_dir / filename

        # Create PDF
        doc = SimpleDocTemplate(
            str(filepath),
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )

        # Container for elements
        elements = []

        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=1  # Center
        )

        heading1_style = ParagraphStyle(
            'CustomHeading1',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            spaceBefore=12
        )

        heading2_style = ParagraphStyle(
            'CustomHeading2',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=10,
            spaceBefore=10
        )

        # Title Page
        elements.append(Paragraph('Website Strategy Framework', title_style))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f'{business_name}', styles['Title']))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f'Generated: {datetime.now().strftime("%B %d, %Y")}', styles['Normal']))
        elements.append(PageBreak())

        # Executive Summary
        elements.append(Paragraph('Executive Summary', heading1_style))
        elements.append(Paragraph(
            f'This document provides a comprehensive website strategy for {business_name}, covering all aspects needed to plan, design, and launch an effective web presence.',
            styles['Normal']
        ))
        elements.append(Spacer(1, 12))

        # Add key sections (abbreviated for PDF)
        elements.append(Paragraph('1. Discovery & Strategy', heading1_style))
        elements.append(Paragraph('Comprehensive analysis of business goals, target audience, competitors, value proposition, and success metrics.', styles['Normal']))
        elements.append(Spacer(1, 12))

        elements.append(Paragraph('2. Planning & Information Architecture', heading1_style))
        elements.append(Paragraph('Complete sitemap, user journey maps, feature requirements, and tech stack recommendations.', styles['Normal']))
        elements.append(Spacer(1, 12))

        elements.append(Paragraph('3. Content Creation', heading1_style))
        elements.append(Paragraph('Full website copywriting for all pages, visual asset requirements, SEO strategy, and brand voice guidelines.', styles['Normal']))
        elements.append(Spacer(1, 12))

        # Note about full details
        elements.append(Paragraph(
            '<i>Note: For complete details, including full page-by-page copywriting, refer to the Word document version of this strategy.</i>',
            styles['Normal']
        ))

        # Build PDF
        doc.build(elements)

        print(f"[OK] PDF created: {filepath}")
        return filepath


def main():
    """Main execution function"""
    print("=" * 60)
    print("Website Strategy Framework Generator")
    print("=" * 60)
    print()

    # Interactive questionnaire
    print("Let's gather information about your business.\n")

    business_info = {}

    business_info['business_name'] = input("Business Name: ").strip()
    print()

    print("Core Services/Products (describe what you offer):")
    business_info['core_services'] = input("  > ").strip()
    print()

    print("Positioning & Mission (your brand positioning and mission statement):")
    business_info['mission'] = input("  > ").strip()
    print()

    print("How You Operate (brief description of how the business operates):")
    business_info['operations'] = input("  > ").strip()
    print()

    print("Current Strategic Direction (goals, growth plans, market position):")
    business_info['strategic_direction'] = input("  > ").strip()
    print()

    # Generate strategy
    generator = WebsiteStrategyGenerator()
    generator.gather_business_info(business_info)

    print("\n" + "=" * 60)
    print("Generating your comprehensive website strategy...")
    print("=" * 60 + "\n")

    discovery, planning, content = generator.generate_full_document()

    print("\n" + "=" * 60)
    print("[SUCCESS] Strategy Generation Complete!")
    print("=" * 60)
    print(f"\nYour strategy documents are ready in the .tmp/ directory:")
    print(f"  - Word Doc (.docx) - Full detailed strategy with all copywriting")
    if PDF_AVAILABLE:
        print(f"  - PDF (.pdf) - Executive summary version")
    print(f"\n[LOCATION] {Path('.tmp').absolute()}")
    print("\nNext Steps:")
    print("  1. Review the complete strategy document")
    print("  2. Refine copy based on your brand voice")
    print("  3. Share with your design/development team")
    print("  4. Begin implementation following the roadmap")
    print()


if __name__ == "__main__":
    main()
