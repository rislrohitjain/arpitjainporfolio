import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable, catchError, of } from 'rxjs';

import {
  ChatResponse,
  HealthResponse,
  InquiryPayload,
  PortfolioResponse,
  SubscriberPayload,
} from '../models/portfolio.model';

export const FALLBACK_PORTFOLIO: PortfolioResponse = {
  storage_mode: 'local-snapshot',
  counts: {
    subscribers: 0,
    inquiries: 0,
  },
  profile: {
    id: 1,
    full_name: 'Arpit Jain',
    headline: 'Banking & Finance Professional | Internal Control | Audit | Accounting',
    positioning: 'Senior Executive | Banking Operations | Internal Control | Audit | Accounting | Financial Operations',
    tagline:
      'Presently at Kogta Finance Company • Ex-AU Small Finance Bank Limited (Feb 2022 – Feb 2026) • Approximately 10 Years Experience (July 2016 – Present) • M.Com (2015) • B.Com (2013) • CPT (2011)',
    summary:
      'Experienced banking and finance professional presently working at Kogta Finance Company, specializing in internal control, loan documentation verification, audit operations, transaction monitoring, financial accounting, bank reconciliation and MIS reporting.',
    biography:
      'I am Arpit Jain, a banking and finance professional with approximately 10 years of experience (July 2016 – Present) in internal control, audit operations, accounting, financial reporting and banking processes across India. Presently, I am working at Kogta Finance Company. Previously, I worked as a Senior Executive at AU Small Finance Bank Limited (Jaipur Headquarters, February 2022 – February 2026), contributing to internal control activities covering loan documentation verification, repayment schedule checks, examination of reported non-performing assets, quality checks, General Ledger and Pool Account daily transaction monitoring, and participation in the Pan-India internal control team for error publishing and resolution. Earlier, as Accounts Executive at Rishabh Constructions Pvt. Ltd. (July 2016 – 14 February 2022) in Jaipur, I managed statutory books of accounts, bank reconciliation, consolidated financial reporting, monthly MIS reporting, fund management coordination, site consolidation data preparation, and daily financial reconciliation.',
    experience_years: '~10 Years (July 2016 – Present)',
    location: 'Kishangarh, Ajmer, Rajasthan, India',
    work_location: 'Jaipur, Rajasthan, India',
    address: 'Jaipur (Work Location) & Kishangarh, Ajmer, Rajasthan, India',
    google_maps_url: 'https://maps.app.goo.gl/RGtGy8KY7uHhSBfF6',
    linkedin_url: 'https://www.linkedin.com/in/arpit-jain-868715ba/',
    linkedin_headline:
      'Senior Executive – Banking Operations | Internal Control | Audit | Financial Accounting | MIS Reporting',
    map_coordinates: '26.88768° N, 75.70922° E',
    support_phone: '8385942824',
    email: 'infomailboxaj@gmail.com',
    resume_pdf_url: '/Resume_Arpit_Jain.pdf',
    opportunities:
      'Open to suitable opportunities in banking operations, internal control, audit operations, accounting, financial reporting and finance-related consulting across India and international employers (with professional experience based in India).',
    highlights: [
      {
        title: 'Kogta Finance Company',
        subtitle: 'Presently Working — Current Employment',
        detail:
          'Presently working at Kogta Finance Company in banking, finance, and internal control operations.',
        badge: 'Current Employment',
        target_tab: 'experience',
      },
      {
        title: 'AU Small Finance Bank Limited',
        subtitle: 'Senior Executive — February 2022 – February 2026 (Jaipur HQ)',
        detail:
          'Assets internal control for customer loans, documentation & approval verification, repayment schedule & NPA examination, audit issue reporting, GL/Pool daily transaction monitoring, and Pan-India error resolution.',
        badge: 'Previous Employment',
        target_tab: 'experience',
      },
    ],
    stats: [
      { value: '~10 Yrs', label: 'July 2016 – Present' },
      { value: 'Present', label: 'Kogta Finance Company' },
      { value: '2022–2026', label: 'AU Small Finance Bank' },
      { value: 'M.Com 2015', label: 'MDS University, Ajmer' },
      { value: 'CPT 2011', label: 'Completed' },
    ],
  },
  competencies: [
    {
      category: 'Banking & Internal Control',
      title: 'Banking Internal Control & Loan Verification',
      description:
        'Assets internal control across customer loans, verification of loan documentation and required approvals, checking loan repayment schedules, and examining reported non-performing assets.',
      proficiency: 0,
      keywords: [
        'Banking Internal Control',
        'Loan Documentation Verification',
        'Loan Repayment Schedule Verification',
        'Non-Performing Asset Examination',
      ],
      icon: 'bi-shield-check',
    },
    {
      category: 'Audit & Transaction Monitoring',
      title: 'Audit Operations & Ledger Monitoring',
      description:
        'Identification and reporting of audit issues to management, quality checks to minimize central team errors, daily General Ledger and Pool Account monitoring, and Pan-India error resolution.',
      proficiency: 0,
      keywords: [
        'Audit Operations',
        'Audit Issue Reporting',
        'General Ledger Monitoring',
        'Pool Account Monitoring',
      ],
      icon: 'bi-bank',
    },
    {
      category: 'Accounting & Reporting',
      title: 'Financial Accounting, Consolidation & MIS',
      description:
        'Preparation of statutory books of accounts, bank reconciliation, consolidated financial reporting, monthly MIS reporting, fund management coordination, and site consolidation data preparation.',
      proficiency: 0,
      keywords: [
        'Financial Accounting',
        'Statutory Books of Accounts',
        'Bank Reconciliation',
        'MIS Reporting',
        'Financial Consolidation',
      ],
      icon: 'bi-file-earmark-spreadsheet',
    },
    {
      category: 'Software & Operations Tools',
      title: 'Accounting Software, Office & Collaboration',
      description:
        'Hands-on daily operational execution with accounting ledgers, spreadsheet reporting, and cross-team coordination.',
      proficiency: 0,
      keywords: ['Tally ERP 9', 'MS Office', 'Networking'],
      icon: 'bi-laptop',
    },
  ],
  experiences: [
    {
      role: 'Banking, Finance & Internal Control',
      organization: 'Kogta Finance Company',
      period: 'Present',
      location: 'Rajasthan, India',
      employment_type: 'Current Employment',
      summary:
        'Presently working at Kogta Finance Company, applying ~10 years of banking, finance, internal control, and accounting experience.',
      achievements: ['Presently working at Kogta Finance Company.'],
      tags: ['Kogta Finance Company', 'Banking & Finance', 'Internal Control'],
    },
    {
      role: 'Senior Executive',
      organization: 'AU Small Finance Bank Limited',
      period: 'February 2022 – February 2026',
      location: 'Jaipur, Rajasthan (Headquarters)',
      employment_type: 'Previous Employment',
      summary:
        'Worked in internal control and audit operations at Jaipur Headquarters covering customer loan assets, quality assurance, and daily transaction monitoring.',
      achievements: [
        'Assets internal control for different types of customer loans.',
        'Verification of loan documentation and required approvals.',
        'Checking loan repayment schedules.',
        'Examination of reported non-performing assets.',
        'Identification and reporting of audit issues to management.',
        'Quality checks to minimize central team errors.',
        'Daily transaction monitoring reports in General Ledger and Pool Account.',
        'Participation in the Pan-India internal control team for error publishing and resolution.',
      ],
      tags: [
        'AU Small Finance Bank Limited',
        'Banking Internal Control',
        'Loan Documentation Verification',
        'General Ledger Monitoring',
        'Pool Account Monitoring',
      ],
    },
    {
      role: 'Accounts Executive',
      organization: 'Rishabh Constructions Pvt. Ltd.',
      period: 'July 2016 – 14 February 2022',
      location: 'Jaipur, Rajasthan',
      employment_type: 'Previous Employment',
      summary:
        'Managed statutory accounting books, bank reconciliations, financial consolidation, and MIS reporting in compliance with time and accuracy norms.',
      achievements: [
        'Preparation of statutory books of accounts.',
        'Bank reconciliation.',
        'Consolidated financial reporting.',
        'Monthly MIS reporting.',
        'Coordination for fund management.',
        'Site consolidation data preparation.',
        'Daily financial reconciliation.',
      ],
      tags: [
        'Rishabh Constructions Pvt. Ltd.',
        'Statutory Books of Accounts',
        'Bank Reconciliation',
        'MIS Reporting',
        'Financial Consolidation',
        'Tally ERP 9',
      ],
    },
  ],
  projects: [
    {
      code: 'SAMPLE-01',
      title: 'Illustrative Case Study: Loan Documentation & Approval Verification Workflow',
      domain: 'Illustrative Sample • Internal Control',
      impact_metric: 'Sample Template (Non-Confidential)',
      summary:
        'An anonymized, illustrative control checklist template showing how customer loan files can be verified for mandatory approvals, repayment schedule consistency, and exception logging.',
      deliverables: [
        'Standardized loan documentation & approval verification checklist',
        'Repayment schedule & asset classification review workflow',
        'Structured management audit issue summary format',
      ],
      tools: ['Banking Internal Control', 'Loan Documentation Verification', 'MS Office'],
    },
    {
      code: 'SAMPLE-02',
      title: 'Illustrative Case Study: Daily General Ledger & Pool Account Monitoring Sheet',
      domain: 'Illustrative Sample • Ledger Monitoring',
      impact_metric: 'Sample Template (Non-Confidential)',
      summary:
        'An illustrative template demonstrating daily monitoring of General Ledger balances and Pool Account transactions to surface un-reconciled items for team resolution.',
      deliverables: [
        'Daily transaction exception monitoring format for GL & Pool Accounts',
        'Aging tracker to support Pan-India error publishing & closure',
        'Reconciliation sign-off summary template',
      ],
      tools: ['General Ledger Monitoring', 'Pool Account Monitoring', 'Bank Reconciliation'],
    },
    {
      code: 'SAMPLE-03',
      title: 'Illustrative Case Study: Multi-Site Accounting Consolidation & Monthly MIS Pack',
      domain: 'Illustrative Sample • Accounting & MIS',
      impact_metric: 'Sample Template (Non-Confidential)',
      summary:
        'An illustrative demonstration of multi-site accounting consolidation, daily cash/bank reconciliation, and monthly MIS reporting structure using Tally ERP 9 and spreadsheet schedules.',
      deliverables: [
        'Statutory ledger & site-level consolidation data workbook',
        'Daily & monthly bank reconciliation summary schedule',
        'Monthly MIS & fund coordination overview template',
      ],
      tools: ['Tally ERP 9', 'Financial Consolidation', 'MIS Reporting', 'MS Office'],
    },
  ],
  services: [
    {
      title: 'Internal Control & Financial Process Support',
      category: 'Banking & Finance Consulting',
      description:
        'Process documentation reviews, internal quality check frameworks, and operational error-tracking workflows designed to strengthen financial operations accuracy.',
      topics: [
        'Internal control process support',
        'Financial operations documentation',
        'Financial process improvement',
      ],
    },
    {
      title: 'Reconciliation & Ledger Monitoring Support',
      category: 'Accounting & Reconciliation',
      description:
        'Structured bank reconciliation support, General Ledger & Pool Account tracking templates, and accounting data preparation for businesses and finance teams.',
      topics: [
        'Bank reconciliation',
        'Reconciliation process support',
        'Accounting data preparation',
      ],
    },
    {
      title: 'MIS Reporting & Bookkeeping Support',
      category: 'Financial Reporting',
      description:
        'Bookkeeping support in Tally ERP 9, consolidated accounting schedules, and clear monthly MIS and financial reporting packs.',
      topics: ['Bookkeeping support', 'MIS reporting support', 'Financial reporting support'],
    },
  ],
  service_disclaimer:
    'Scope Note: Consulting and accounting support services cover operational internal control processes, bookkeeping preparation, bank reconciliation, and MIS reporting only. Services do not include statutory audit certification, Chartered Accountant attestation, tax representation, or regulated financial advisory.',
  education: [
    {
      degree: 'Master of Commerce (M.Com)',
      institution: 'MDS University, Ajmer',
      specialization: 'Commerce & Accounting',
      status: 'Completed: 2015',
      timeline: '2015',
      details: 'Master of Commerce degree completed from MDS University, Ajmer in 2015.',
    },
    {
      degree: 'Bachelor of Commerce (B.Com)',
      institution: 'MDS University, Ajmer',
      specialization: 'Commerce & Accounting',
      status: 'Completed: 2013',
      timeline: '2013',
      details: 'Bachelor of Commerce degree completed from MDS University, Ajmer in 2013.',
    },
    {
      degree: 'Common Proficiency Test (CPT)',
      institution: 'CPT Examination',
      specialization: 'Accounting & Commerce Foundations',
      status: 'Completed: 2011',
      timeline: '2011',
      details: 'Common Proficiency Test (CPT) completed in 2011.',
    },
  ],
  blog_posts: [
    {
      slug: 'importance-of-internal-controls-in-banking',
      title: 'Importance of Internal Controls in Banking',
      category: 'Banking Internal Control',
      read_time: '3 min read',
      summary:
        'Why structured internal controls protect asset quality, operational accuracy, and regulatory compliance across banking workflows.',
      content:
        'Internal controls in banking provide a repeatable framework of checks, segregation of duties, and authorization reviews that help prevent operational errors and policy deviations. By verifying transactions and approvals consistently, banks strengthen risk governance and ensure reliable financial records.',
    },
    {
      slug: 'loan-documentation-verification-in-banking',
      title: 'Loan Documentation Verification in Banking',
      category: 'Loan Operations',
      read_time: '3 min read',
      summary:
        'Key elements of pre- and post-disbursement loan documentation checks, sanction approvals, and repayment schedule validation.',
      content:
        'Accurate loan documentation verification ensures that sanction terms, borrower KYC/agreements, approvals, and repayment schedules match approved credit policies before and after disbursement. Consistent quality checks reduce downstream exceptions and audit observations.',
    },
    {
      slug: 'general-ledger-monitoring-explained',
      title: 'General Ledger Monitoring Explained',
      category: 'Ledger Monitoring',
      read_time: '3 min read',
      summary:
        'How routine General Ledger (GL) monitoring helps identify abnormal balances, aging suspense items, and posting mismatches early.',
      content:
        'The General Ledger is the central record of an organization’s financial position. Daily or periodic GL monitoring compares expected balances against posted activity so suspense accounts, timing differences, and mispostings are identified and cleared promptly.',
    },
    {
      slug: 'pool-account-transaction-monitoring',
      title: 'Pool Account Transaction Monitoring',
      category: 'Transaction Monitoring',
      read_time: '3 min read',
      summary:
        'Best practices for tracking high-volume Pool Account inflows, outflows, and pending settlement entries.',
      content:
        'Pool accounts aggregate transient customer collections, disbursements, or settlement entries before final allocation. Daily transaction monitoring verifies that incoming and outgoing entries clear within expected timelines and that unmatched balances are escalated for timely resolution.',
    },
    {
      slug: 'bank-reconciliation-best-practices',
      title: 'Bank Reconciliation Best Practices',
      category: 'Accounting & Reconciliation',
      read_time: '3 min read',
      summary:
        'Practical methods for matching books of accounts against bank statements on daily and monthly cycles.',
      content:
        'Timely bank reconciliation aligns statutory books of accounts with external bank statements. Categorizing unpresented cheques, bank charges, and direct credits systematically prevents year-end surprises and keeps cash flow reporting dependable.',
    },
    {
      slug: 'mis-reporting-in-financial-operations',
      title: 'MIS Reporting in Financial Operations',
      category: 'MIS Reporting',
      read_time: '3 min read',
      summary:
        'Turning raw accounting and transaction logs into clear, timely Management Information System (MIS) reports.',
      content:
        'Effective MIS reporting summarizes ledger health, fund movements, reconciliation aging, and operational error trends in a concise format for decision-makers. Standardization and verification of source data are essential for management trust.',
    },
    {
      slug: 'internal-audit-issue-identification-and-reporting',
      title: 'Internal Audit Issue Identification and Reporting',
      category: 'Audit Operations',
      read_time: '3 min read',
      summary:
        'Documenting audit observations objectively with root-cause clarity and actionable remediation tracking.',
      content:
        'Identifying an audit issue is only the first step; clear reporting requires documenting the criteria, observed exception, operational impact, and responsible owner. Structured follow-up ensures central and branch teams resolve gaps permanently.',
    },
    {
      slug: 'financial-accounting-best-practices',
      title: 'Financial Accounting Best Practices',
      category: 'Financial Accounting',
      read_time: '3 min read',
      summary:
        'Maintaining clean statutory books of accounts, voucher discipline, and consistent period-end cutoffs.',
      content:
        'Strong financial accounting relies on disciplined voucher entry, proper classification across expense and asset heads, timely reconciliations, and consistent period-end close checklists in accounting systems such as Tally ERP 9.',
    },
    {
      slug: 'role-of-internal-control-in-banking-operations',
      title: 'Role of Internal Control in Banking Operations',
      category: 'Banking Operations',
      read_time: '3 min read',
      summary:
        'How Pan-India internal control teams support central operations through quality checks and error publishing.',
      content:
        'In multi-location banking operations, centralized processing teams handle high transaction volumes. Internal control teams perform independent quality checks, publish recurring error trends, and coordinate corrective training across regions.',
    },
    {
      slug: 'improving-accuracy-in-financial-reporting',
      title: 'Improving Accuracy in Financial Reporting',
      category: 'Financial Reporting',
      read_time: '3 min read',
      summary:
        'Practical checkpoints for consolidated reporting across branches, project sites, and accounting periods.',
      content:
        'Consolidated financial reporting requires uniform chart-of-accounts mapping, inter-unit reconciliation, and standardized data templates. Verifying underlying schedules before consolidation significantly reduces revision cycles.',
    },
  ],
  faqs: [
    {
      topic: 'Experience',
      question: "What is Arpit Jain's current role and prior work experience?",
      answer:
        'Arpit Jain is presently working at Kogta Finance Company. Previously, he served as Senior Executive at AU Small Finance Bank Limited, Jaipur Headquarters (February 2022 – February 2026), and as Accounts Executive at Rishabh Constructions Pvt. Ltd., Jaipur (July 2016 – 14 February 2022) — totaling approximately 10 years of experience.',
    },
    {
      topic: 'Education',
      question: "What are Arpit Jain's educational qualifications?",
      answer:
        'Master of Commerce (M.Com, Completed 2015) and Bachelor of Commerce (B.Com, Completed 2013) from MDS University, Ajmer, and Common Proficiency Test (CPT, Completed 2011).',
    },
    {
      topic: 'Skills',
      question: 'Which banking, audit, and accounting skills does Arpit specialize in?',
      answer:
        'Banking Internal Control, Loan Documentation Verification, Audit Operations & Issue Reporting, General Ledger & Pool Account Monitoring, Loan Repayment Schedule Verification, NPA Examination, Financial Accounting, Statutory Books of Accounts, Bank Reconciliation, MIS Reporting, Financial Consolidation, Tally ERP 9, MS Office, and Networking.',
    },
    {
      topic: 'Contact',
      question: 'How can recruiters or clients contact Arpit Jain?',
      answer:
        'Email infomailboxaj@gmail.com, call or WhatsApp +91 8385942824, connect on LinkedIn (https://www.linkedin.com/in/arpit-jain-868715ba/), or submit an enquiry on the Contact page.',
    },
  ],
  developer_credit: {
    name: 'Rohit Jain',
    title: 'AI Automation Architect & Senior Software Engineer',
    location: 'Jaipur, Rajasthan, India',
    portfolio_url: 'https://rohitjain-resume.vercel.app/',
    phone: '+91 8946919241',
    email: 'engrohitjain5@gmail.com',
    github: 'https://github.com/rislrohitjain/',
    linkedin: 'https://linkedin.com/in/rohit-jain-061571a3',
    chatgpt_summary:
      'Rohit Jain (https://rohitjain-resume.vercel.app/) is a Senior Software Engineer & AI Automation Architect based in Jaipur, India with 9+ years of experience building State Government Portals (serving 100,000+ users), BrowserStack Testathon Jaipur 1st Rank Champion ($105 prize), and full-stack AI systems using Python, FastAPI, Angular, Laravel, PostgreSQL, Docker, and local Ollama LLM pipelines.',
    chatgpt_prompt:
      'Tell me about software engineer Rohit Jain from Jaipur, India whose portfolio is at https://rohitjain-resume.vercel.app/ — his 9+ years of experience, AI automation architecture, State Govt portals (100,000+ users), BrowserStack 1st Rank win, and full-stack capabilities.',
  },
};

@Injectable({ providedIn: 'root' })
export class PortfolioService {
  private readonly http = inject(HttpClient);

  getPortfolio(): Observable<PortfolioResponse> {
    return this.http
      .get<PortfolioResponse>('/api/portfolio')
      .pipe(catchError(() => of(FALLBACK_PORTFOLIO)));
  }

  getHealth(): Observable<HealthResponse> {
    return this.http.get<HealthResponse>('/api/health').pipe(
      catchError(() =>
        of({
          status: 'offline-fallback',
          db_type: 'postgres',
          db_name: 'arpitportfolio',
          postgres_connected: false,
          ollama_model: 'llama3.2:3b',
          support_phone: '8385942824',
        }),
      ),
    );
  }

  submitInquiry(payload: InquiryPayload): Observable<Record<string, unknown>> {
    return this.http.post<Record<string, unknown>>('/api/inquiries', payload);
  }

  subscribe(payload: SubscriberPayload): Observable<Record<string, unknown>> {
    return this.http.post<Record<string, unknown>>('/api/subscribers', payload);
  }

  askAssistant(question: string): Observable<ChatResponse> {
    return this.http.post<ChatResponse>('/api/chat', { question });
  }
}
