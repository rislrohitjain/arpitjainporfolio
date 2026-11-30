"""Idempotent seed data and in-memory fallback dataset synced from Arpit Jain's updated Resume & LinkedIn."""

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
    """Return canonical portfolio dataset built from the updated Resume PDF and LinkedIn profile."""
    settings = get_settings()
    phone = settings.SUPPORT_PHONE

    return {
        "profile": {
            "id": 1,
            "full_name": "Arpit Jain",
            "headline": "Banking & Finance Professional | Internal Control | Audit | Accounting",
            "positioning": (
                "Senior Executive at Kogta Financial (India) Limited | Ex-AU Small Finance Bank (Assistant Manager) | "
                "Financial Analysis, Internal Control, Compliance & Portfolio Analysis"
            ),
            "tagline": (
                "Senior Executive at Kogta Financial (India) Limited (Mar 2026 – Present) • "
                "Ex-Assistant Manager, AU Small Finance Bank Ltd. (Feb 2022 – Feb 2026) • "
                "~10 Years Experience (2016 – Present) • MBA (Finance & Banking, Pursuing) • M.Com (2015) • B.Com (2013) • CPT (2011)"
            ),
            "summary": (
                "Dynamic financial, banking, and internal control professional with ~10 years of experience in "
                "internal audit & risk control, General Ledger & Pool Account transaction monitoring, portfolio "
                "analysis, process automation, financial accounting, bank reconciliation, and MIS reporting."
            ),
            "biography": (
                "I am Arpit Jain, a banking and finance professional based in Jaipur, Rajasthan, India with "
                "approximately 10 years of experience (2016 – Present) across financial services, internal control, "
                "auditing, and corporate accounting. Since March 2026, I have been serving as Senior Executive at "
                "Kogta Financial (India) Limited in Jaipur, working as a key member of the strategy team responsible "
                "for automating manual processes, driving process implementation and improvements, and executing "
                "portfolio analysis. Previously, I spent over 4 years at AU Small Finance Bank Ltd., Jaipur — rising "
                "from Senior Executive – Internal Control (Feb 2022 – Apr 2025) to Assistant Manager – Internal Control "
                "& Audit (Apr 2025 – Feb 2026), handling daily General Ledger & Pool Account monitoring, customer "
                "communication data analysis, risk-based audits, quality checks, and Pan-India error resolution. "
                "Earlier, at Rishabh Constructions Pvt. Ltd., Jaipur (Jul 2016 – Feb 2022), I served as Accounts "
                "Executive / Senior Accountant managing statutory books of accounts, reconciliations, budgeting, "
                "MIS reporting, fund management, and site-level financial consolidation."
            ),
            "experience_years": "~10 Years (2016 – Present)",
            "location": "Jaipur, Rajasthan, India",
            "work_location": "Jaipur, Rajasthan, India",
            "address": "Flat 103, Astha Empire II, Chordiya City, Jaipur – 302026 (Rajasthan)",
            "google_maps_url": "https://maps.app.goo.gl/RGtGy8KY7uHhSBfF6",
            "linkedin_url": "https://www.linkedin.com/in/arpit-jain-868715ba/",
            "linkedin_headline": (
                "Dynamic Financial Professional | Expertise in Financial Analysis, Compliance, Business Development, "
                "Risk Assessment & Customer Management | Strong Leadership & Problem-Solving Skills"
            ),
            "languages": ["English (Full Professional)", "Hindi (Full Professional)"],
            "map_coordinates": "26.88768° N, 75.70922° E",
            "support_phone": phone,
            "email": "infomailboxaj@gmail.com",
            "resume_pdf_url": "/Resume_Arpit_Jain.pdf",
            "opportunities": (
                "Open to leadership and specialist opportunities in Internal Control & Audit, Banking Operations, "
                "Portfolio & Financial Analysis, Compliance, Accounting, and MIS Reporting across India and global teams."
            ),
            "highlights": [
                {
                    "title": "Kogta Financial (India) Limited, Jaipur",
                    "subtitle": "Senior Executive — March 2026 – Present",
                    "detail": (
                        "Key strategy team member driving automation of manual processes, process implementation & "
                        "improvements, and portfolio performance analysis."
                    ),
                    "badge": "Current Employment",
                    "target_tab": "experience",
                },
                {
                    "title": "AU Small Finance Bank Ltd., Jaipur",
                    "subtitle": "Assistant Manager (Apr 2025 – Feb 2026) & Senior Executive (Feb 2022 – Apr 2025)",
                    "detail": (
                        "General Ledger & Pool Account monitoring, customer communication audits, risk-based audits, "
                        "central team quality checks, and Pan-India error resolution."
                    ),
                    "badge": "4+ Years Banking Audit",
                    "target_tab": "experience",
                },
            ],
            "stats": [
                {"value": "~10 Yrs", "label": "2016 – Present"},
                {"value": "Mar 2026+", "label": "Kogta Financial Ltd."},
                {"value": "4+ Yrs", "label": "AU Small Finance Bank"},
                {"value": "M.Com 2015", "label": "MDSU, Ajmer"},
                {"value": "MBA", "label": "VG University (Pursuing)"},
            ],
        },
        "competencies": [
            {
                "category": "Internal Audit & Risk Control",
                "title": "Internal Control, Compliance & Risk Audits",
                "description": (
                    "Risk-based audits, compliance checks, audit issue reporting with actionable insights, "
                    "quality checks to minimize central team errors, and Pan-India error resolution."
                ),
                "proficiency": 0,
                "keywords": [
                    "Internal Audit & Risk Control",
                    "Risk-Based Audits & Compliance",
                    "Pan-India Error Resolution",
                    "Customer Communication Audits",
                    "Risk Assessment",
                ],
                "icon": "bi-shield-check",
                "sort_order": 1,
            },
            {
                "category": "Ledger, Portfolio & Automation",
                "title": "Transaction Monitoring, Portfolio Analysis & Process Automation",
                "description": (
                    "Daily transaction monitoring in General Ledger & Pool Accounts, portfolio performance analysis, "
                    "automation of manual processes, and cross-functional process improvements."
                ),
                "proficiency": 0,
                "keywords": [
                    "General Ledger & Pool Accounts",
                    "Transaction Monitoring & Reporting",
                    "Portfolio Analysis",
                    "Process Automation & Improvements",
                ],
                "icon": "bi-graph-up-arrow",
                "sort_order": 2,
            },
            {
                "category": "Financial Accounting & MIS",
                "title": "Statutory Accounting, Consolidation & Reporting",
                "description": (
                    "Statutory books of accounts, bank & site-level reconciliations, consolidated financial reports, "
                    "budgeting, financial data analysis, and monthly MIS & fund management."
                ),
                "proficiency": 0,
                "keywords": [
                    "Financial Data Analysis",
                    "MIS Reporting & Reconciliation",
                    "Statutory Books & Consolidation",
                    "Budgeting & Fund Management",
                ],
                "icon": "bi-file-earmark-spreadsheet",
                "sort_order": 3,
            },
            {
                "category": "Tools, Leadership & Languages",
                "title": "Software Tools & Professional Capabilities",
                "description": (
                    "Accounting & office platforms paired with customer management, business development, leadership, "
                    "and bilingual communication (English & Hindi — Full Professional)."
                ),
                "proficiency": 0,
                "keywords": [
                    "Tally ERP 9",
                    "MS Office",
                    "Customer Management & Leadership",
                    "English & Hindi (Full Professional)",
                ],
                "icon": "bi-laptop",
                "sort_order": 4,
            },
        ],
        "experiences": [
            {
                "role": "Senior Executive",
                "organization": "Kogta Financial (India) Limited",
                "period": "March 2026 – Present",
                "location": "Jaipur, Rajasthan, India",
                "employment_type": "Current Employment",
                "summary": (
                    "Working in the strategy and financial operations function in Jaipur, focused on process automation, "
                    "operational process improvements, and portfolio performance analysis."
                ),
                "achievements": [
                    "Key member in strategy team responsible for automating existing manual processes.",
                    "Process implementation and continuous operational improvements.",
                    "Portfolio Analysis — analyze, identify, and action on portfolio performance.",
                ],
                "tags": [
                    "Kogta Financial (India) Limited",
                    "Process Automation",
                    "Portfolio Analysis",
                    "Process Implementation",
                ],
                "sort_order": 1,
            },
            {
                "role": "Assistant Manager – Internal Control & Audit",
                "organization": "AU Small Finance Bank Ltd.",
                "period": "April 2025 – February 2026",
                "location": "Jaipur, Rajasthan",
                "employment_type": "Previous Employment (Promotion)",
                "summary": (
                    "Led daily GL & Pool Account monitoring, customer communication data audits, and management "
                    "support for risk-based audits and compliance checks."
                ),
                "achievements": [
                    "Monitored daily transactions in General Ledger & Pool Accounts.",
                    "Conducted data analysis for customer communication (welcome, reset, and closure letters).",
                    "Supported management in risk-based audits and regulatory compliance checks.",
                ],
                "tags": [
                    "AU Small Finance Bank Ltd.",
                    "GL & Pool Accounts",
                    "Customer Communication Audits",
                    "Risk-Based Audits",
                ],
                "sort_order": 2,
            },
            {
                "role": "Senior Executive – Internal Control",
                "organization": "AU Small Finance Bank Ltd.",
                "period": "February 2022 – April 2025",
                "location": "Jaipur, Rajasthan",
                "employment_type": "Previous Employment",
                "summary": (
                    "Executed internal control reviews, quality assurance checks, financial analysis, risk assessment, "
                    "and Pan-India internal control error reporting and resolution."
                ),
                "achievements": [
                    "Identified and reported audit findings with actionable insights.",
                    "Conducted quality checks to minimize central team errors.",
                    "Member of Pan-India Internal Control Team for error reporting & resolution.",
                    "Applied financial analysis, compliance, risk assessment, customer management, leadership, and problem-solving.",
                ],
                "tags": [
                    "AU Small Finance Bank Ltd.",
                    "Internal Control",
                    "Quality Checks",
                    "Pan-India Error Resolution",
                ],
                "sort_order": 3,
            },
            {
                "role": "Accounts Executive / Senior Accountant",
                "organization": "Rishabh Constructions Pvt. Ltd.",
                "period": "July 2016 – February 2022",
                "location": "Jaipur, Rajasthan",
                "employment_type": "Previous Employment",
                "summary": (
                    "Managed statutory books of accounts, reconciliations, consolidated reporting, MIS coordination, "
                    "audits, and budgeting across a 5.5+ year tenure."
                ),
                "achievements": [
                    "Prepared statutory books of accounts, bank reconciliations & consolidated reports.",
                    "Coordinated monthly MIS reporting & fund management.",
                    "Oversaw site-level financial consolidation & daily reconciliations.",
                    "Managed financial records, compliance, audit coordination, budgeting, and financial analysis in Tally ERP 9.",
                ],
                "tags": [
                    "Rishabh Constructions Pvt. Ltd.",
                    "Statutory Books",
                    "Bank Reconciliation",
                    "MIS Reporting",
                    "Tally ERP 9",
                ],
                "sort_order": 4,
            },
        ],
        "projects": [
            {
                "code": "SAMPLE-01",
                "title": "Illustrative Case Study: Manual Process Automation & Portfolio Performance Tracker",
                "domain": "Illustrative Sample • Strategy & Analytics",
                "impact_metric": "Sample Template (Non-Confidential)",
                "summary": (
                    "An anonymized, illustrative workflow template demonstrating how manual operational spreadsheets "
                    "can be automated into structured portfolio performance tracking and exception alerts."
                ),
                "deliverables": [
                    "Automated manual data-cleanup & validation workflow template",
                    "Portfolio performance variance & action-item dashboard structure",
                    "Standardized operational process improvement checklist",
                ],
                "tools": ["Process Automation", "Portfolio Analysis", "MS Office"],
                "sort_order": 1,
            },
            {
                "code": "SAMPLE-02",
                "title": "Illustrative Case Study: General Ledger, Pool Account & Customer Communication Audit",
                "domain": "Illustrative Sample • Internal Control & Audit",
                "impact_metric": "Sample Template (Non-Confidential)",
                "summary": (
                    "An illustrative template showing daily GL & Pool Account monitoring paired with audit sampling "
                    "for customer communication templates (welcome, reset, and closure letters)."
                ),
                "deliverables": [
                    "Daily transaction exception monitoring sheet for GL & Pool Accounts",
                    "Customer communication accuracy & compliance audit checklist",
                    "Pan-India error tracking & remediation log format",
                ],
                "tools": ["GL & Pool Monitoring", "Customer Communication Audits", "Internal Audit"],
                "sort_order": 2,
            },
            {
                "code": "SAMPLE-03",
                "title": "Illustrative Case Study: Multi-Site Accounting Consolidation & Monthly MIS Pack",
                "domain": "Illustrative Sample • Accounting & MIS",
                "impact_metric": "Sample Template (Non-Confidential)",
                "summary": (
                    "An illustrative demonstration of multi-site accounting consolidation, daily cash/bank reconciliation, "
                    "budgeting schedules, and monthly MIS reporting using Tally ERP 9."
                ),
                "deliverables": [
                    "Statutory ledger & site-level consolidation data workbook",
                    "Daily & monthly bank reconciliation summary schedule",
                    "Monthly MIS, budgeting & fund management coordination template",
                ],
                "tools": ["Tally ERP 9", "Financial Consolidation", "MIS Reporting", "MS Office"],
                "sort_order": 3,
            },
        ],
        "services": [
            {
                "title": "Internal Control, Audit & Process Automation Support",
                "category": "Banking & Finance Consulting",
                "description": (
                    "Process documentation reviews, manual workflow automation, internal quality check frameworks, "
                    "and portfolio/exception monitoring workflows."
                ),
                "topics": [
                    "Internal control process support",
                    "Financial operations documentation",
                    "Financial process improvement",
                ],
            },
            {
                "title": "Reconciliation & Ledger Monitoring Support",
                "category": "Accounting & Reconciliation",
                "description": (
                    "Structured bank reconciliation support, General Ledger & Pool Account tracking templates, and "
                    "accounting data preparation for businesses and finance teams."
                ),
                "topics": [
                    "Bank reconciliation",
                    "Reconciliation process support",
                    "Accounting data preparation",
                ],
            },
            {
                "title": "MIS Reporting & Bookkeeping Support",
                "category": "Financial Reporting",
                "description": (
                    "Bookkeeping support in Tally ERP 9, consolidated accounting schedules, budgeting coordination, "
                    "and monthly MIS & financial reporting packs."
                ),
                "topics": [
                    "Bookkeeping support",
                    "MIS reporting support",
                    "Financial reporting support",
                ],
            },
        ],
        "service_disclaimer": (
            "Scope Note: Consulting and accounting support services cover operational internal control processes, "
            "bookkeeping preparation, bank reconciliation, and MIS reporting only. Services do not include statutory "
            "audit certification, Chartered Accountant attestation, tax representation, or regulated financial advisory."
        ),
        "education": [
            {
                "degree": "MBA (Finance & Banking)",
                "institution": "VG University, Jaipur",
                "specialization": "Finance & Banking",
                "status": "Pursuing",
                "timeline": "Pursuing",
                "details": "Postgraduate MBA program in Finance & Banking at VG University, Jaipur.",
                "sort_order": 1,
            },
            {
                "degree": "Master of Commerce (M.Com — Finance & Accounts)",
                "institution": "Maharshi Dayanand Saraswati University (MDSU), Ajmer",
                "specialization": "Finance, Accounts & Business/Commerce",
                "status": "Completed (2015)",
                "timeline": "2013 – 2015",
                "details": "Master of Commerce (M.Com) in Finance & Accounts completed from MDS University, Ajmer in 2015.",
                "sort_order": 2,
            },
            {
                "degree": "Bachelor of Commerce (B.Com)",
                "institution": "Maharshi Dayanand Saraswati University (MDSU), Ajmer",
                "specialization": "Commerce & Accounting",
                "status": "Completed (2013)",
                "timeline": "2013",
                "details": "Bachelor of Commerce degree completed from MDS University, Ajmer in 2013.",
                "sort_order": 3,
            },
            {
                "degree": "CPT (CA – Foundation)",
                "institution": "ICAI Common Proficiency Test",
                "specialization": "Accounting & Commerce Foundations",
                "status": "Qualified (2011)",
                "timeline": "2011",
                "details": "Qualified Common Proficiency Test (CPT / CA Foundation) in 2011.",
                "sort_order": 4,
            },
        ],
        "blog_posts": [
            {
                "slug": "importance-of-internal-controls-in-banking",
                "title": "Importance of Internal Controls in Banking",
                "category": "Banking Internal Control",
                "read_time": "3 min read",
                "summary": "Why structured internal controls protect asset quality, operational accuracy, and regulatory compliance across banking workflows.",
                "content": (
                    "Internal controls in banking provide a repeatable framework of checks, segregation of duties, and "
                    "authorization reviews that help prevent operational errors and policy deviations. By verifying "
                    "transactions and approvals consistently, institutions strengthen risk governance and ensure reliable financial records."
                ),
            },
            {
                "slug": "loan-documentation-verification-in-banking",
                "title": "Loan Documentation Verification in Banking",
                "category": "Loan Operations",
                "read_time": "3 min read",
                "summary": "Key elements of pre- and post-disbursement loan documentation checks, sanction approvals, and repayment schedule validation.",
                "content": (
                    "Accurate loan documentation verification ensures that sanction terms, borrower KYC/agreements, "
                    "approvals, and repayment schedules match approved credit policies before and after disbursement. "
                    "Consistent quality checks reduce downstream exceptions and audit observations."
                ),
            },
            {
                "slug": "general-ledger-monitoring-explained",
                "title": "General Ledger Monitoring Explained",
                "category": "Ledger Monitoring",
                "read_time": "3 min read",
                "summary": "How routine General Ledger (GL) monitoring helps identify abnormal balances, aging suspense items, and posting mismatches early.",
                "content": (
                    "The General Ledger is the central record of an organization's financial position. Daily or periodic "
                    "GL monitoring compares expected balances against posted activity so suspense accounts, timing "
                    "differences, and mispostings are identified and cleared promptly."
                ),
            },
            {
                "slug": "pool-account-transaction-monitoring",
                "title": "Pool Account Transaction Monitoring",
                "category": "Transaction Monitoring",
                "read_time": "3 min read",
                "summary": "Best practices for tracking high-volume Pool Account inflows, outflows, and pending settlement entries.",
                "content": (
                    "Pool accounts aggregate transient customer collections, disbursements, or settlement entries before "
                    "final allocation. Daily transaction monitoring verifies that incoming and outgoing entries clear within "
                    "expected timelines and that unmatched balances are escalated for timely resolution."
                ),
            },
            {
                "slug": "bank-reconciliation-best-practices",
                "title": "Bank Reconciliation Best Practices",
                "category": "Accounting & Reconciliation",
                "read_time": "3 min read",
                "summary": "Practical methods for matching books of accounts against bank statements on daily and monthly cycles.",
                "content": (
                    "Timely bank reconciliation aligns statutory books of accounts with external bank statements. "
                    "Categorizing unpresented cheques, bank charges, and direct credits systematically prevents "
                    "year-end surprises and keeps cash flow reporting dependable."
                ),
            },
            {
                "slug": "mis-reporting-in-financial-operations",
                "title": "MIS Reporting in Financial Operations",
                "category": "MIS Reporting",
                "read_time": "3 min read",
                "summary": "Turning raw accounting and transaction logs into clear, timely Management Information System (MIS) reports.",
                "content": (
                    "Effective MIS reporting summarizes ledger health, fund movements, reconciliation aging, and "
                    "operational error trends in a concise format for decision-makers. Standardization and "
                    "verification of source data are essential for management trust."
                ),
            },
            {
                "slug": "internal-audit-issue-identification-and-reporting",
                "title": "Internal Audit Issue Identification and Reporting",
                "category": "Audit Operations",
                "read_time": "3 min read",
                "summary": "Documenting audit observations objectively with root-cause clarity and actionable remediation tracking.",
                "content": (
                    "Identifying an audit issue is only the first step; clear reporting requires documenting the "
                    "criteria, observed exception, operational impact, and responsible owner. Structured follow-up "
                    "ensures central and branch teams resolve gaps permanently."
                ),
            },
            {
                "slug": "financial-accounting-best-practices",
                "title": "Financial Accounting Best Practices",
                "category": "Financial Accounting",
                "read_time": "3 min read",
                "summary": "Maintaining clean statutory books of accounts, voucher discipline, and consistent period-end cutoffs.",
                "content": (
                    "Strong financial accounting relies on disciplined voucher entry, proper classification across "
                    "expense and asset heads, timely reconciliations, and consistent period-end close checklists "
                    "in accounting systems such as Tally ERP 9."
                ),
            },
            {
                "slug": "role-of-internal-control-in-banking-operations",
                "title": "Role of Internal Control in Banking Operations",
                "category": "Banking Operations",
                "read_time": "3 min read",
                "summary": "How Pan-India internal control teams support central operations through quality checks and error publishing.",
                "content": (
                    "In multi-location banking operations, centralized processing teams handle high transaction volumes. "
                    "Internal control teams perform independent quality checks, publish recurring error trends, and "
                    "coordinate corrective training across regions."
                ),
            },
            {
                "slug": "improving-accuracy-in-financial-reporting",
                "title": "Improving Accuracy in Financial Reporting",
                "category": "Financial Reporting",
                "read_time": "3 min read",
                "summary": "Practical checkpoints for consolidated reporting across branches, project sites, and accounting periods.",
                "content": (
                    "Consolidated financial reporting requires uniform chart-of-accounts mapping, inter-unit "
                    "reconciliation, and standardized data templates. Verifying underlying schedules before "
                    "consolidation significantly reduces revision cycles."
                ),
            },
        ],
        "faqs": [
            {
                "topic": "Experience",
                "question": "What is Arpit Jain's current role and prior work experience?",
                "answer": (
                    "Arpit Jain is presently Senior Executive at Kogta Financial (India) Limited, Jaipur (March 2026 – Present). "
                    "Previously, he worked at AU Small Finance Bank Ltd., Jaipur as Assistant Manager – Internal Control & Audit "
                    "(Apr 2025 – Feb 2026) and Senior Executive – Internal Control (Feb 2022 – Apr 2025), and at Rishabh "
                    "Constructions Pvt. Ltd., Jaipur as Accounts Executive / Senior Accountant (Jul 2016 – Feb 2022)."
                ),
                "sort_order": 1,
            },
            {
                "topic": "Education",
                "question": "What are Arpit Jain's educational qualifications?",
                "answer": (
                    "He is pursuing an MBA (Finance & Banking) at VG University, Jaipur, holds an M.Com (Finance & Accounts, 2015) "
                    "and B.Com (2013) from MDS University, Ajmer, and qualified CPT (CA – Foundation) in 2011."
                ),
                "sort_order": 2,
            },
            {
                "topic": "Skills",
                "question": "What are Arpit Jain's top skills and tools?",
                "answer": (
                    "Internal Audit & Risk Control, General Ledger & Pool Account Transaction Monitoring, Portfolio Analysis, "
                    "Manual Process Automation & Process Improvements, Customer Communication Audits, Financial Data Analysis, "
                    "MIS Reporting & Reconciliations, Statutory Books, MS Office, and Tally ERP 9."
                ),
                "sort_order": 3,
            },
            {
                "topic": "Contact",
                "question": "How can recruiters or clients contact Arpit Jain?",
                "answer": (
                    f"Email infomailboxaj@gmail.com, call or WhatsApp +91 {phone}, connect on LinkedIn "
                    "(https://www.linkedin.com/in/arpit-jain-868715ba/), or submit an enquiry on the Contact page."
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
