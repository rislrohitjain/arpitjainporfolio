import { Routes } from '@angular/router';

import { PortfolioPageComponent } from './pages/portfolio-page.component';

export const routes: Routes = [
  {
    path: '',
    component: PortfolioPageComponent,
    data: {
      page: 'home',
      path: '/',
      breadcrumbName: 'Home',
      title: 'Arpit Jain | Banking, Finance & Internal Control Professional',
      description:
        'Arpit Jain is a banking and finance professional with approximately 10 years of experience in internal control, audit operations, accounting, financial reporting and banking operations in India.',
    },
  },
  {
    path: 'about',
    component: PortfolioPageComponent,
    data: {
      page: 'about',
      path: '/about',
      breadcrumbName: 'About',
      title: 'About Arpit Jain | Banking, Internal Control, Audit & Strategy Biography',
      description:
        'Professional biography of Arpit Jain — Senior Executive at Kogta Financial (India) Limited (Mar 2026 – Present), ex-Assistant Manager at AU Small Finance Bank Ltd. (Feb 2022 – Feb 2026), and ex-Accounts Executive / Senior Accountant at Rishabh Constructions Pvt. Ltd. (Jul 2016 – Feb 2022).',
    },
  },
  {
    path: 'experience',
    component: PortfolioPageComponent,
    data: {
      page: 'experience',
      path: '/experience',
      breadcrumbName: 'Experience',
      title: 'Professional Experience | Arpit Jain — Kogta Financial, AU Bank & Rishabh Constructions',
      description:
        'Chronological career timeline of Arpit Jain: Kogta Financial (India) Limited (Mar 2026 – Present), AU Small Finance Bank Ltd. (Feb 2022 – Feb 2026), and Rishabh Constructions Pvt. Ltd. (Jul 2016 – Feb 2022).',
    },
  },
  {
    path: 'skills',
    component: PortfolioPageComponent,
    data: {
      page: 'skills',
      path: '/skills',
      breadcrumbName: 'Skills',
      title: 'Skills & Expertise | Arpit Jain — Banking Internal Control, Audit & Tally ERP 9',
      description:
        'Technical and professional skills of Arpit Jain across banking internal control, loan documentation verification, GL & Pool account monitoring, bank reconciliation, MIS reporting, and Tally ERP 9.',
    },
  },
  {
    path: 'services',
    component: PortfolioPageComponent,
    data: {
      page: 'services',
      path: '/services',
      breadcrumbName: 'Services',
      title: 'Services | Accounting, Reconciliation & MIS Support — Arpit Jain',
      description:
        'Accounting support, bank reconciliation, MIS reporting, and internal control process documentation support by Arpit Jain for businesses and financial operations teams.',
    },
  },
  {
    path: 'projects',
    component: PortfolioPageComponent,
    data: {
      page: 'projects',
      path: '/projects',
      breadcrumbName: 'Projects & Case Studies',
      title: 'Case Study Templates | Internal Control, GL Monitoring & MIS — Arpit Jain',
      description:
        'Anonymized, illustrative case-study templates demonstrating loan documentation verification, General Ledger and Pool Account monitoring, and multi-site accounting consolidation.',
    },
  },
  {
    path: 'blog',
    component: PortfolioPageComponent,
    data: {
      page: 'blog',
      path: '/blog',
      breadcrumbName: 'Insights & Blog',
      title: 'Banking Internal Control, Audit & Accounting Insights | Arpit Jain',
      description:
        'Educational articles on banking internal controls, loan documentation verification, General Ledger and Pool Account monitoring, bank reconciliation, and MIS reporting.',
    },
  },
  {
    path: 'contact',
    component: PortfolioPageComponent,
    data: {
      page: 'contact',
      path: '/contact',
      breadcrumbName: 'Contact',
      title: 'Contact Arpit Jain | Job Opportunities, Consulting & Accounting Enquiries',
      description:
        'Contact Arpit Jain for banking operations, internal control, audit operations, accounting support, or MIS reporting via email (infomailboxaj@gmail.com), WhatsApp (+91 8385942824), or enquiry form.',
    },
  },
  { path: '**', redirectTo: '' },
];
