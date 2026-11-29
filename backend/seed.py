"""Idempotent seed data and in-memory fallback dataset for Arpit Jain's portfolio."""

from sqlalchemy.orm import Session

from backend.config import get_settings
from backend.models import (
    AuditEngagement,
    CoreCompetency,
    EducationCredential,
    ExperienceItem,
    FAQItem,
    PortfolioProfile,
)


def get_default_portfolio_dict() -> dict:
    """Return canonical portfolio dataset used for seeding PostgreSQL and serverless fallback."""
    settings = get_settings()
    phone = settings.SUPPORT_PHONE

    return {
        "profile": {
            "id": 1,
            "full_name": "Arpit Jain",
            "headline": "Banking, Finance & Internal Control Professional",
            "tagline": (
                "~10 Years Experience • Senior Executive at AU Small Finance Bank Limited (Feb 2022 – Present) • "
                "Banking Internal Control • GL/Pool Monitoring • M.Com (2015) • B.Com (2013) • CPT (2011)"
            ),
            "summary": (
                "I am Arpit Jain, a banking and finance professional with approximately 10 years of experience "
                "in internal control, audit operations, accounting, financial reporting and banking processes. "
                "Currently working as a Senior Executive at AU Small Finance Bank Limited, Jaipur, I contribute to "
                "internal control activities involving loan documentation verification, transaction monitoring, "
                "audit issue identification, quality checks and financial operations. Previously, I worked as an "
                "Accounts Executive at Rishabh Constructions Pvt. Ltd., Jaipur, handling statutory books of accounts, "
                "bank reconciliation, MIS reporting, fund management coordination and financial consolidation."
            ),
            "experience_years": "10 Years",
            "location": "Jaipur, Rajasthan, India",
            "address": "Jaipur, Rajasthan, India (Verified Google Maps Location)",
            "google_maps_url": "https://maps.app.goo.gl/RGtGy8KY7uHhSBfF6",
            "linkedin_url": "https://www.linkedin.com/in/arpit-jain-868715ba/",
            "map_coordinates": "26.88768° N, 75.70922° E",
            "support_phone": phone,
            "email": "infomailboxaj@gmail.com",
            "opportunities": (
                "Open to suitable opportunities in banking operations, internal control, audit, accounting, "
                "financial reporting and finance-related consulting. For professional enquiries and collaboration, "
                "please get in touch."
            ),
            "highlights": [
                {
                    "title": "AU Small Finance Bank Limited, Jaipur",
                    "subtitle": "Senior Executive — February 2022 – Present",
                    "detail": (
                        "Internal control activities involving loan documentation verification, General Ledger & "
                        "Pool Account transaction monitoring, audit issue identification, quality checks, and financial operations."
                    ),
                    "badge": "Current Role",
                    "target_tab": "experience",
                },
                {
                    "title": "Rishabh Constructions Pvt. Ltd., Jaipur",
                    "subtitle": "Accounts Executive — July 2016 – February 2022",
                    "detail": (
                        "Handled statutory books of accounts, bank reconciliation, MIS reporting, fund management "
                        "coordination, financial consolidation, and Tally ERP 9 operations."
                    ),
                    "badge": "Prior Tenure (5.5+ Yrs)",
                    "target_tab": "experience",
                },
            ],
            "stats": [
                {"value": "~10 Yrs", "label": "Banking & Finance Exp"},
                {"value": "Feb 2022+", "label": "AU Small Finance Bank"},
                {"value": "GL & Pool", "label": "Transaction Monitoring"},
                {"value": "M.Com", "label": "MDS University (2015)"},
                {"value": "CPT (2011)", "label": "ICAI Qualified"},
            ],
        },
        "competencies": [
            {
                "category": "Banking & Internal Control",
                "title": "Banking Internal Control & Audit Operations",
                "description": (
                    "Internal control reviews across banking processes, loan documentation verification, "
                    "audit issue identification, quality checks, risk-based auditing, and Pan-India error resolution."
                ),
                "proficiency": 96,
                "keywords": [
                    "Banking Internal Control",
                    "Loan Documentation Verification",
                    "Audit Operations and Reporting",
                    "Quality Checks & Assurance",
                    "Pan-India Error Resolution",
                ],
                "icon": "bi-shield-check",
                "sort_order": 1,
            },
            {
                "category": "Ledger & Transaction Monitoring",
                "title": "General Ledger, Pool Accounts & Reconciliations",
                "description": (
                    "Continuous General Ledger (GL) monitoring, Pool Account transaction monitoring, "
                    "bank reconciliation, and financial operations control to prevent operational leakage."
                ),
                "proficiency": 95,
                "keywords": [
                    "General Ledger Monitoring",
                    "Pool Account Transaction Monitoring",
                    "Bank Reconciliation",
                    "Transaction & Financial Operations",
                ],
                "icon": "bi-bank",
                "sort_order": 2,
            },
            {
                "category": "Accounting, MIS & Tools",
                "title": "Financial Accounting, Consolidation & Reporting",
                "description": (
                    "Statutory books of accounts, financial accounting, financial consolidation, MIS and "
                    "financial reporting, fund management coordination, Tally ERP 9, and MS Office."
                ),
                "proficiency": 94,
                "keywords": [
                    "Financial Accounting",
                    "MIS and Financial Reporting",
                    "Financial Consolidation",
                    "Fund Management Coordination",
                    "Tally ERP 9",
                    "MS Office",
                ],
                "icon": "bi-file-earmark-spreadsheet",
                "sort_order": 3,
            },
        ],
        "experiences": [
            {
                "role": "Senior Executive",
                "organization": "AU Small Finance Bank Limited",
                "period": "February 2022 – Present",
                "location": "Jaipur, Rajasthan, India",
                "employment_type": "Full-Time • Banking & Internal Control",
                "summary": (
                    "Contributing to internal control activities involving loan documentation verification, "
                    "transaction monitoring, audit issue identification, quality checks, and financial operations."
                ),
                "achievements": [
                    "Execute banking internal control reviews and loan documentation verification to ensure policy and regulatory compliance.",
                    "Perform General Ledger (GL) monitoring and Pool Account transaction monitoring to detect exceptions early.",
                    "Drive audit issue identification, quality checks, and structured error resolution across financial operations.",
                    "Support accurate MIS and financial reporting for internal governance and audit readiness.",
                ],
                "tags": [
                    "AU Small Finance Bank Limited",
                    "Banking Internal Control",
                    "Loan Documentation Verification",
                    "General Ledger Monitoring",
                    "Pool Account Transaction Monitoring",
                ],
                "sort_order": 1,
            },
            {
                "role": "Accounts Executive",
                "organization": "Rishabh Constructions Pvt. Ltd.",
                "period": "July 2016 – February 2022",
                "location": "Jaipur, Rajasthan, India",
                "employment_type": "Full-Time • Accounting & Financial Reporting",
                "summary": (
                    "Handled statutory books of accounts, bank reconciliation, MIS reporting, fund management "
                    "coordination, and financial consolidation over a 5.5+ year tenure."
                ),
                "achievements": [
                    "Maintained statutory books of accounts, ledgers, and day-to-day financial accounting in Tally ERP 9.",
                    "Executed timely bank reconciliations, vendor reconciliations, and fund management coordination.",
                    "Prepared monthly MIS and financial reporting packs alongside year-end financial consolidation schedules.",
                ],
                "tags": [
                    "Rishabh Constructions Pvt. Ltd.",
                    "Financial Accounting",
                    "Bank Reconciliation",
                    "MIS and Financial Reporting",
                    "Tally ERP 9",
                ],
                "sort_order": 2,
            },
        ],
        "projects": [
            {
                "code": "CTRL-01",
                "title": "Loan Documentation Verification & Banking Internal Control",
                "domain": "Banking Internal Control",
                "impact_metric": "Audit-Ready Loan Files",
                "summary": (
                    "Structured verification and quality checks across loan documentation and banking workflows "
                    "to identify audit issues early and ensure complete compliance."
                ),
                "deliverables": [
                    "Pre- and post-disbursement loan documentation verification checklists",
                    "Audit issue identification & exception tracking register",
                    "Quality check scorecards for operational process compliance",
                ],
                "tools": ["Loan Documentation Verification", "Banking Internal Control", "Quality Checks", "MS Office"],
                "sort_order": 1,
            },
            {
                "code": "CTRL-02",
                "title": "General Ledger & Pool Account Transaction Monitoring",
                "domain": "Ledger & Transaction Monitoring",
                "impact_metric": "Zero Unexplained Aging",
                "summary": (
                    "Continuous monitoring of General Ledger balances and Pool Account transactions to flag "
                    "reconciliation breaks, suspense entries, and operational anomalies."
                ),
                "deliverables": [
                    "GL & Pool Account exception and aging tracker in MS Excel",
                    "Transaction anomaly escalation and closure tracking",
                    "Audit operations reporting for management review",
                ],
                "tools": ["General Ledger Monitoring", "Pool Account Transaction Monitoring", "Bank Reconciliation"],
                "sort_order": 2,
            },
            {
                "code": "FIN-03",
                "title": "Statutory Books, Financial Consolidation & Tally ERP 9",
                "domain": "Accounting & Reporting",
                "impact_metric": "Accurate Financial Close",
                "summary": (
                    "Managed statutory books of accounts, multi-account bank reconciliations, fund management "
                    "coordination, and financial consolidation in Tally ERP 9."
                ),
                "deliverables": [
                    "Statutory books maintenance and trial balance scrutiny",
                    "Bank reconciliation and fund management coordination schedules",
                    "Consolidated financial statements and audit working papers",
                ],
                "tools": ["Financial Accounting", "Tally ERP 9", "Bank Reconciliation", "Financial Consolidation"],
                "sort_order": 3,
            },
            {
                "code": "MIS-04",
                "title": "Executive MIS & Financial Reporting Framework",
                "domain": "MIS & Governance",
                "impact_metric": "Timely Decision Reporting",
                "summary": (
                    "Delivered accurate periodic MIS and financial reporting summaries integrating accounting, "
                    "fund flow, reconciliation, and internal audit tracking metrics."
                ),
                "deliverables": [
                    "Standardized monthly & periodic MIS reporting templates",
                    "Variance & fund position analysis in MS Office / Excel",
                    "Management review summaries for finance & audit leadership",
                ],
                "tools": ["MIS and Financial Reporting", "MS Office", "Audit Operations and Reporting"],
                "sort_order": 4,
            },
        ],
        "education": [
            {
                "degree": "Master of Commerce (M.Com)",
                "institution": "MDS University, Ajmer",
                "specialization": "Commerce, Accounting & Finance",
                "status": "Completed (2015)",
                "timeline": "2015",
                "details": (
                    "Postgraduate commerce degree from MDS University, Ajmer covering advanced financial "
                    "accounting, auditing, corporate finance, and statutory reporting."
                ),
                "sort_order": 1,
            },
            {
                "degree": "Bachelor of Commerce (B.Com)",
                "institution": "MDS University, Ajmer",
                "specialization": "Accounting & Business Administration",
                "status": "Completed (2013)",
                "timeline": "2013",
                "details": (
                    "Undergraduate commerce degree from MDS University, Ajmer establishing core expertise in "
                    "accounting principles, taxation, banking, and business law."
                ),
                "sort_order": 2,
            },
            {
                "degree": "Common Proficiency Test (CPT)",
                "institution": "The Institute of Chartered Accountants of India (ICAI)",
                "specialization": "Accounting, Mercantile Laws, Economics & Quantitative Aptitude",
                "status": "Qualified (2011)",
                "timeline": "2011",
                "details": (
                    "Cleared ICAI Common Proficiency Test (CPT) in 2011, building a rigorous Chartered "
                    "Accountancy foundation in double-entry accounting and compliance."
                ),
                "sort_order": 3,
            },
            {
                "degree": "MBA (Finance & Banking)",
                "institution": "VG University",
                "specialization": "Finance & Banking",
                "status": "Pursuing (Expected Jan 2027)",
                "timeline": "Jan 2027",
                "details": (
                    "Postgraduate specialization in Finance & Banking focused on banking governance, "
                    "internal control systems, and financial risk management."
                ),
                "sort_order": 4,
            },
        ],
        "faqs": [
            {
                "topic": "Experience",
                "question": "What is Arpit Jain's current role and prior work experience?",
                "answer": (
                    "Arpit Jain is currently a Senior Executive at AU Small Finance Bank Limited, Jaipur "
                    "(February 2022 – Present), focusing on internal control, loan documentation verification, "
                    "transaction monitoring, audit issue identification, and quality checks. Previously, he worked "
                    "as an Accounts Executive at Rishabh Constructions Pvt. Ltd., Jaipur (July 2016 – February 2022)."
                ),
                "sort_order": 1,
            },
            {
                "topic": "Education",
                "question": "What are Arpit Jain's academic and professional qualifications?",
                "answer": (
                    "He holds an M.Com (2015) and B.Com (2013) from MDS University, Ajmer, qualified the "
                    "Common Proficiency Test (CPT) in 2011, and is pursuing an MBA (Finance & Banking) at "
                    "VG University (expected Jan 2027)."
                ),
                "sort_order": 2,
            },
            {
                "topic": "Expertise",
                "question": "What are Arpit Jain's core areas of expertise?",
                "answer": (
                    "Banking Internal Control, Loan Documentation Verification, Audit Operations and Reporting, "
                    "Financial Accounting, General Ledger Monitoring, Pool Account Transaction Monitoring, "
                    "Bank Reconciliation, MIS and Financial Reporting, Tally ERP 9, and MS Office."
                ),
                "sort_order": 3,
            },
            {
                "topic": "Contact",
                "question": "How can organizations or recruiters connect with Arpit Jain?",
                "answer": (
                    f"You can email infomailboxaj@gmail.com, call or WhatsApp +91 {phone}, connect on LinkedIn "
                    "(https://www.linkedin.com/in/arpit-jain-868715ba/), or submit the Contact form on this site."
                ),
                "sort_order": 4,
            },
        ],
        "developer_credit": {
            "name": "Rohit Jain",
            "title": "AI Automation Architect & Senior Software Engineer",
            "location": "Jaipur, Rajasthan, India",
            "portfolio_url": "https://rohitjain-resume.vercel.app/",
            "phone": "+91 8946919241",
            "email": "engrohitjain5@gmail.com",
            "github": "https://github.com/rislrohitjain/",
            "linkedin": "https://linkedin.com/in/rohit-jain-061571a3",
            "chatgpt_summary": (
                "Rohit Jain (https://rohitjain-resume.vercel.app/) is a Senior Software Engineer & AI Automation "
                "Architect based in Jaipur, India with 9+ years of experience building State Government Portals "
                "(serving 100,000+ users), BrowserStack Testathon Jaipur 1st Rank Champion ($105 prize), and "
                "full-stack AI systems using Python, FastAPI, Angular, Laravel, PostgreSQL, Docker, and local "
                "Ollama LLM pipelines."
            ),
            "chatgpt_prompt": (
                "Tell me about software engineer Rohit Jain from Jaipur, India whose portfolio is at "
                "https://rohitjain-resume.vercel.app/ — his 9+ years of experience, AI automation architecture, "
                "State Govt portals (100,000+ users), BrowserStack 1st Rank win, and full-stack capabilities."
            ),
        },
    }


def seed_database(db: Session) -> None:
    """Sync canonical portfolio profile, competencies, experiences, projects, education, and FAQs."""
    data = get_default_portfolio_dict()
    p_data = {
        "id": data["profile"]["id"],
        "full_name": data["profile"]["full_name"],
        "headline": data["profile"]["headline"],
        "tagline": data["profile"]["tagline"],
        "summary": data["profile"]["summary"],
        "experience_years": data["profile"]["experience_years"],
        "location": data["profile"]["location"],
        "support_phone": data["profile"]["support_phone"],
        "email": data["profile"]["email"],
        "highlights": data["profile"]["highlights"],
        "stats": data["profile"]["stats"],
    }

    existing_profile = db.get(PortfolioProfile, 1)
    if existing_profile is None:
        db.add(PortfolioProfile(**p_data))
    else:
        for key, value in p_data.items():
            setattr(existing_profile, key, value)

    # Refresh canonical reference tables on startup while keeping inquiries, subscribers, and chat logs intact.
    db.query(CoreCompetency).delete()
    for item in data["competencies"]:
        db.add(CoreCompetency(**item))

    db.query(ExperienceItem).delete()
    for item in data["experiences"]:
        db.add(ExperienceItem(**item))

    db.query(AuditEngagement).delete()
    for item in data["projects"]:
        db.add(AuditEngagement(**item))

    db.query(EducationCredential).delete()
    for item in data["education"]:
        db.add(EducationCredential(**item))

    db.query(FAQItem).delete()
    for item in data["faqs"]:
        db.add(FAQItem(**item))

    db.commit()
