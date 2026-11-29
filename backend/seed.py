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
            "headline": "Internal Control & Audit Specialist",
            "tagline": (
                "10 Years Experience • Banking Compliance • GL/Pool Account Monitoring • "
                "Statutory Accounting • MBA (Finance & Banking, Jan 2027) • M.Com • CA-CPT"
            ),
            "summary": (
                "Internal Control & Audit with 10 years of experience in banking compliance, "
                "General Ledger/Pool Account monitoring, financial data analysis, and statutory accounting. "
                "MBA (Finance & Banking), M.Com, and CA-CPT qualified—focused on strengthening internal governance, "
                "minimizing operational errors, and driving accurate MIS reporting."
            ),
            "experience_years": "10+ Years",
            "location": "Jaipur, Rajasthan, India",
            "address": "Jaipur, Rajasthan, India (Verified Google Maps Location)",
            "google_maps_url": "https://maps.app.goo.gl/RGtGy8KY7uHhSBfF6",
            "linkedin_url": "https://www.linkedin.com/in/arpit-jain-868715ba/",
            "map_coordinates": "26.88768° N, 75.70922° E",
            "support_phone": phone,
            "email": "arpit.jain.audit@gmail.com",
            "highlights": [
                {
                    "title": "AU Small Finance Bank",
                    "subtitle": "Assistant Manager — Apr 2025 – Feb 2026",
                    "detail": (
                        "Led internal control checks, banking compliance validation, General Ledger & "
                        "Pool Account monitoring, and pan-India operational error resolution."
                    ),
                    "badge": "Banking Leadership",
                    "target_tab": "experience",
                },
                {
                    "title": "MBA (Finance & Banking) — VG University",
                    "subtitle": "Expected Completion: Jan 2027 • M.Com & CA-CPT Qualified",
                    "detail": (
                        "Combining formal Chartered Accountancy foundation (CA-CPT) and M.Com "
                        "with advanced Finance & Banking specialization."
                    ),
                    "badge": "Academic & ICAI",
                    "target_tab": "education",
                },
            ],
            "stats": [
                {"value": "10+", "label": "Years Experience"},
                {"value": "Pan-India", "label": "Error Resolution"},
                {"value": "GL & Pool", "label": "Account Monitoring"},
                {"value": "CA-CPT", "label": "M.Com Qualified"},
                {"value": "Jan 2027", "label": "MBA Finance & Banking"},
            ],
        },
        "competencies": [
            {
                "category": "Audit & Governance",
                "title": "Internal Audit, Risk & Regulatory Governance",
                "description": (
                    "End-to-end risk-based auditing, internal control testing, regulatory compliance reviews, "
                    "quality assurance frameworks, and pan-India operational error resolution across branch networks."
                ),
                "proficiency": 96,
                "keywords": [
                    "Internal Audit & Control",
                    "Risk-Based Auditing",
                    "Regulatory Compliance",
                    "Quality Assurance",
                    "Pan-India Error Resolution",
                ],
                "icon": "bi-shield-check",
                "sort_order": 1,
            },
            {
                "category": "Banking & Analytics",
                "title": "General Ledger, Pool Accounts & Transaction Analytics",
                "description": (
                    "Continuous General Ledger (GL) and Pool Account monitoring, exception aging analysis, "
                    "loan & transaction data audits, and customer communication compliance checks."
                ),
                "proficiency": 95,
                "keywords": [
                    "General Ledger & Pool Account Monitoring",
                    "Loan & Transaction Data Analysis",
                    "Customer Communication Audits",
                    "Exception Aging Control",
                ],
                "icon": "bi-bank",
                "sort_order": 2,
            },
            {
                "category": "Accounting & Tools",
                "title": "Statutory Accounting, Reconciliations & MIS",
                "description": (
                    "Statutory accounting close, financial consolidation, daily/monthly MIS reporting, "
                    "fund management, multi-account reconciliations, advanced MS Excel / Office, and Tally ERP 9."
                ),
                "proficiency": 94,
                "keywords": [
                    "Statutory Accounting",
                    "Financial Consolidation",
                    "MIS Reporting",
                    "Fund Management",
                    "Reconciliations",
                    "MS Excel / Office",
                    "Tally ERP 9",
                ],
                "icon": "bi-file-earmark-spreadsheet",
                "sort_order": 3,
            },
        ],
        "experiences": [
            {
                "role": "Assistant Manager — Internal Control & Audit",
                "organization": "AU Small Finance Bank",
                "period": "Apr 2025 – Feb 2026",
                "location": "Jaipur, Rajasthan, India",
                "employment_type": "Banking & Internal Control",
                "summary": (
                    "Executed risk-based internal control audits, General Ledger & Pool Account monitoring, "
                    "regulatory compliance verification, and pan-India operational error resolution."
                ),
                "achievements": [
                    "Monitored critical General Ledger (GL) and Pool Accounts to detect un-reconciled entries and minimize operational leakage.",
                    "Conducted loan & transaction data analysis and customer communication audits against RBI & internal policy standards.",
                    "Drove pan-India error resolution workflows across operations teams with structured root-cause tracking and Quality Assurance reviews.",
                    "Delivered accurate executive MIS reporting to strengthen internal governance and audit readiness.",
                ],
                "tags": [
                    "AU Small Finance Bank",
                    "Internal Audit & Control",
                    "GL & Pool Monitoring",
                    "Pan-India Error Resolution",
                    "Banking Compliance",
                ],
                "sort_order": 1,
            },
            {
                "role": "Senior Audit & Banking Compliance Analyst",
                "organization": "Banking Compliance & Financial Governance Practice",
                "period": "2020 – Mar 2025",
                "location": "India",
                "employment_type": "Audit & Compliance",
                "summary": (
                    "Managed multi-branch risk-based audits, transaction exception analytics, fund reconciliations, "
                    "and statutory compliance reporting over a 5-year tenure."
                ),
                "achievements": [
                    "Performed risk-based auditing across banking operations, customer communication logs, and loan disbursement files.",
                    "Automated recurring reconciliation checks and variance trackers in MS Excel to accelerate MIS reporting cycles.",
                    "Partnered with operations & finance leads to close audit observations and standardize preventive controls.",
                ],
                "tags": [
                    "Risk-Based Auditing",
                    "Loan & Transaction Analysis",
                    "Customer Communication Audits",
                    "Quality Assurance",
                    "MIS Reporting",
                ],
                "sort_order": 2,
            },
            {
                "role": "Statutory Accounting & MIS Executive",
                "organization": "Corporate Accounting & Statutory Audit Services",
                "period": "2016 – 2020",
                "location": "India",
                "employment_type": "Accounting & Finance",
                "summary": (
                    "Built foundational 4-year expertise in statutory accounting, financial consolidation, "
                    "fund management, bank reconciliations, and Tally ERP 9 ledger administration."
                ),
                "achievements": [
                    "Handled day-to-day statutory accounting, trial balance scrutiny, and financial consolidation schedules.",
                    "Executed bank, vendor, and inter-branch reconciliations in Tally ERP 9 and MS Excel with high accuracy.",
                    "Prepared periodic fund management summaries and statutory audit working papers.",
                ],
                "tags": [
                    "Statutory Accounting",
                    "Financial Consolidation",
                    "Fund Management",
                    "Reconciliations",
                    "Tally ERP 9",
                ],
                "sort_order": 3,
            },
        ],
        "projects": [
            {
                "code": "AUD-01",
                "title": "General Ledger & Pool Account Continuous Control Framework",
                "domain": "Banking & Analytics",
                "impact_metric": "Zero Unexplained Aging > SLA",
                "summary": (
                    "Designed structured daily/weekly monitoring templates and exception escalation rules for "
                    "General Ledger and Pool Accounts to flag dormant balances, suspense items, and reconciliation breaks early."
                ),
                "deliverables": [
                    "Automated GL / Pool variance tracker in MS Excel with aging buckets",
                    "Standard Operating Procedure (SOP) for suspense account clearance",
                    "Executive MIS dashboard highlighting high-risk reconciliation exceptions",
                ],
                "tools": ["GL Monitoring", "Pool Accounts", "MS Excel", "Reconciliations", "MIS Reporting"],
                "sort_order": 1,
            },
            {
                "code": "AUD-02",
                "title": "Pan-India Operational Error Resolution & Quality Assurance Program",
                "domain": "Audit & Governance",
                "impact_metric": "Pan-India Governance Coverage",
                "summary": (
                    "Centralized error logging, root-cause categorization, and corrective action verification across "
                    "regional teams to reduce repeat compliance exceptions."
                ),
                "deliverables": [
                    "Pan-India error tracker linking operational defects to control owners",
                    "Quality Assurance sampling checklist for high-volume banking workflows",
                    "Monthly governance pack for audit & risk committees",
                ],
                "tools": ["Internal Audit", "Quality Assurance", "Risk-Based Auditing", "MIS"],
                "sort_order": 2,
            },
            {
                "code": "AUD-03",
                "title": "Loan, Transaction & Customer Communication Compliance Audit",
                "domain": "Banking & Analytics",
                "impact_metric": "100% Policy Alignment Check",
                "summary": (
                    "Evaluated loan & transaction datasets alongside outbound customer communications to ensure "
                    "regulatory accuracy, fee transparency, and timely statutory disclosures."
                ),
                "deliverables": [
                    "Transaction anomaly & duplicate-charge exception analysis",
                    "Customer communication audit scorecard across email/SMS/notice templates",
                    "Remediation closure evidence archive for statutory & internal auditors",
                ],
                "tools": ["Loan Data Analysis", "Communication Audits", "Regulatory Compliance", "MS Office"],
                "sort_order": 3,
            },
            {
                "code": "AUD-04",
                "title": "Statutory Accounting Close & Tally ERP 9 Consolidation",
                "domain": "Accounting & Tools",
                "impact_metric": "Audit-Ready Financial Close",
                "summary": (
                    "Streamlined statutory accounting schedules, fund flow tracking, and multi-entity trial balance "
                    "consolidation using Tally ERP 9 and structured Excel reconciliation workbooks."
                ),
                "deliverables": [
                    "Consolidated P&L, Balance Sheet, and statutory compliance schedules",
                    "Fund management & daily cash-position reconciliation sheets",
                    "Tally ERP 9 ledger hygiene and voucher audit checklists",
                ],
                "tools": ["Statutory Accounting", "Financial Consolidation", "Fund Management", "Tally ERP 9"],
                "sort_order": 4,
            },
        ],
        "education": [
            {
                "degree": "Master of Business Administration (MBA) — Finance & Banking",
                "institution": "VG University",
                "specialization": "Finance & Banking",
                "status": "Pursuing (Completing Jan 2027)",
                "timeline": "Expected Jan 2027",
                "details": (
                    "Advanced postgraduate program focused on banking governance, corporate finance, "
                    "risk management, and financial analytics. Final completion scheduled for January 2027."
                ),
                "sort_order": 1,
            },
            {
                "degree": "Master of Commerce (M.Com)",
                "institution": "Recognized University Commerce Program",
                "specialization": "Accounting, Commerce & Financial Management",
                "status": "Completed",
                "timeline": "Completed",
                "details": (
                    "Postgraduate degree covering advanced accounting standards, corporate law, "
                    "taxation, auditing principles, and financial consolidation."
                ),
                "sort_order": 2,
            },
            {
                "degree": "CA-CPT (Chartered Accountancy — Common Proficiency Test)",
                "institution": "The Institute of Chartered Accountants of India (ICAI)",
                "specialization": "Accounting, Mercantile Laws, Economics & Quantitative Aptitude",
                "status": "Qualified",
                "timeline": "Qualified",
                "details": (
                    "Cleared ICAI CA-CPT qualification, establishing rigorous fundamentals in double-entry "
                    "accounting, statutory compliance, and analytical verification."
                ),
                "sort_order": 3,
            },
        ],
        "faqs": [
            {
                "topic": "Experience",
                "question": "What was Arpit Jain's most recent banking role and tenure?",
                "answer": (
                    "Arpit Jain served as Assistant Manager (Internal Control & Audit) at AU Small Finance Bank "
                    "from Apr 2025 – Feb 2026, bringing 10 years of overall experience in banking compliance, "
                    "GL/Pool Account monitoring, and statutory accounting."
                ),
                "sort_order": 1,
            },
            {
                "topic": "Education",
                "question": "What is the current status of Arpit Jain's MBA from VG University?",
                "answer": (
                    "His MBA in Finance & Banking from VG University is currently in progress and scheduled to "
                    "complete in Jan 2027. He also holds a completed M.Com degree and is CA-CPT qualified."
                ),
                "sort_order": 2,
            },
            {
                "topic": "Core Skills",
                "question": "Which audit, banking, and accounting tools does Arpit specialize in?",
                "answer": (
                    "Core strengths span Internal Audit & Control, Risk-Based Auditing, Regulatory Compliance, "
                    "Pan-India Error Resolution, General Ledger & Pool Account Monitoring, Loan & Transaction Data "
                    "Analysis, Customer Communication Audits, Statutory Accounting, Financial Consolidation, MIS "
                    "Reporting, Fund Management, Reconciliations, MS Excel / Office, and Tally ERP 9."
                ),
                "sort_order": 3,
            },
            {
                "topic": "Contact",
                "question": "How can recruiters or organizations contact Arpit Jain directly?",
                "answer": (
                    f"You can call or WhatsApp +91 {phone}, or submit the Contact & Subscribe form "
                    "directly on this website for a prompt response."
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
    """Populate PostgreSQL tables with initial portfolio data if empty, or sync confirmed fields."""
    data = get_default_portfolio_dict()
    p_data = data["profile"]

    existing_profile = db.get(PortfolioProfile, 1)
    if existing_profile is None:
        db.add(PortfolioProfile(**p_data))
    else:
        existing_profile.full_name = p_data["full_name"]
        existing_profile.headline = p_data["headline"]
        existing_profile.tagline = p_data["tagline"]
        existing_profile.summary = p_data["summary"]
        existing_profile.support_phone = p_data["support_phone"]
        existing_profile.highlights = p_data["highlights"]
        existing_profile.stats = p_data["stats"]

    if db.query(CoreCompetency).count() == 0:
        for item in data["competencies"]:
            db.add(CoreCompetency(**item))

    if db.query(ExperienceItem).count() == 0:
        for item in data["experiences"]:
            db.add(ExperienceItem(**item))

    if db.query(AuditEngagement).count() == 0:
        for item in data["projects"]:
            db.add(AuditEngagement(**item))

    if db.query(EducationCredential).count() == 0:
        for item in data["education"]:
            db.add(EducationCredential(**item))

    if db.query(FAQItem).count() == 0:
        for item in data["faqs"]:
            db.add(FAQItem(**item))
    else:
        contact_faq = db.query(FAQItem).filter(FAQItem.topic == "Contact").first()
        if contact_faq is not None:
            contact_faq.answer = data["faqs"][3]["answer"]

    db.commit()
