import { CommonModule, DOCUMENT } from '@angular/common';
import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';

import {
  HealthResponse,
  InquiryPayload,
  PortfolioResponse,
} from '../models/portfolio.model';
import {
  FALLBACK_PORTFOLIO,
  PortfolioService,
} from '../services/portfolio.service';

export type PortalTab =
  | 'overview'
  | 'competencies'
  | 'experience'
  | 'projects'
  | 'education'
  | 'assistant'
  | 'contact'
  | 'faqs';

interface ChatBubble {
  role: 'user' | 'assistant';
  text: string;
  model?: string;
}

@Component({
  selector: 'app-portfolio-page',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './portfolio-page.component.html',
})
export class PortfolioPageComponent implements OnInit {
  private readonly portfolioService = inject(PortfolioService);
  private readonly document = inject(DOCUMENT);

  readonly portfolio = signal<PortfolioResponse>(FALLBACK_PORTFOLIO);
  readonly health = signal<HealthResponse | null>(null);
  readonly activeTab = signal<PortalTab>('overview');
  readonly theme = signal<'light' | 'dark'>('light');
  readonly fontScale = signal<number>(100);
  readonly mobileDrawerOpen = signal<boolean>(false);
  readonly selectedFaqTopic = signal<string>('All');
  readonly openFaqIndex = signal<number | null>(0);
  readonly copiedChatGpt = signal<boolean>(false);

  // Inquiry form state (persisted to PostgreSQL via /api/inquiries)
  inquiryForm: InquiryPayload = {
    name: '',
    organization: '',
    phone: '',
    email: '',
    service_topic: 'Internal Audit & Control',
    message: '',
  };
  readonly inquirySubmitting = signal<boolean>(false);
  readonly inquirySuccess = signal<string>('');
  readonly inquiryError = signal<string>('');

  // WhatsApp lead generator fields
  waLeadName = '';
  waLeadNeed = 'Internal Control & Audit Role';
  waLeadBrief = '';

  // AI Assistant (Ollama llama3.2:3b) state
  chatInput = '';
  readonly chatLoading = signal<boolean>(false);
  readonly chatHistory = signal<ChatBubble[]>([
    {
      role: 'assistant',
      text: "Hello! I am Arpit Jain's AI Portfolio Assistant (powered by Ollama llama3.2:3b with grounded portfolio fallback). Ask me about his 10 years in Internal Control & Audit, AU Small Finance Bank tenure (Apr 2025 – Feb 2026), GL/Pool monitoring, or VG University MBA (completing Jan 2027).",
      model: 'system-ready',
    },
  ]);

  readonly navItems: { id: PortalTab; label: string; icon: string; badge: string }[] = [
    { id: 'overview', label: 'Overview', icon: 'bi-grid-1x2-fill', badge: 'Portal' },
    { id: 'competencies', label: 'Core Competencies', icon: 'bi-shield-check', badge: '3 Pillars' },
    { id: 'experience', label: 'Experience', icon: 'bi-briefcase-fill', badge: '10+ Yrs' },
    { id: 'projects', label: 'Audit Frameworks', icon: 'bi-journal-check', badge: '4' },
    { id: 'education', label: 'Education', icon: 'bi-mortarboard-fill', badge: 'MBA Jan 2027' },
    { id: 'assistant', label: 'AI Assistant', icon: 'bi-robot', badge: 'Llama 3.2' },
    { id: 'contact', label: 'Contact & Inquiry', icon: 'bi-telephone-fill', badge: 'Direct' },
    { id: 'faqs', label: 'Help & FAQs', icon: 'bi-question-circle-fill', badge: '4 FAQs' },
  ];

  readonly quickTiles = [
    {
      icon: 'bi-shield-check',
      title: 'Internal Audit & Control',
      summary: 'Risk-based auditing, regulatory compliance, Quality Assurance & Pan-India error resolution.',
      cta: 'View Governance',
      tab: 'competencies' as PortalTab,
    },
    {
      icon: 'bi-bank',
      title: 'GL & Pool Account Monitoring',
      summary: 'Continuous General Ledger & Pool account scrutiny, loan & transaction data analysis.',
      cta: 'Inspect Frameworks',
      tab: 'projects' as PortalTab,
    },
    {
      icon: 'bi-building-check',
      title: 'AU Small Finance Bank',
      summary: 'Assistant Manager (Apr 2025 – Feb 2026) driving banking compliance & exception closure.',
      cta: 'See Career Timeline',
      tab: 'experience' as PortalTab,
    },
    {
      icon: 'bi-file-earmark-spreadsheet',
      title: 'Statutory Accounting & Tally ERP 9',
      summary: 'Financial consolidation, fund management, reconciliations, MIS reporting & MS Excel.',
      cta: 'Explore Accounting',
      tab: 'competencies' as PortalTab,
    },
    {
      icon: 'bi-mortarboard',
      title: 'MBA (Jan 2027) • M.Com • CA-CPT',
      summary: 'Pursuing MBA (Finance & Banking) at VG University alongside completed M.Com & CA-CPT.',
      cta: 'View Credentials',
      tab: 'education' as PortalTab,
    },
    {
      icon: 'bi-robot',
      title: 'AI Portfolio Assistant',
      summary: 'Ask questions backed by Ollama (llama3.2:3b) & PostgreSQL portfolio store.',
      cta: 'Ask AI Now',
      tab: 'assistant' as PortalTab,
    },
  ];

  readonly filteredFaqs = computed(() => {
    const topic = this.selectedFaqTopic();
    const list = this.portfolio().faqs;
    return topic === 'All' ? list : list.filter((item) => item.topic === topic);
  });

  readonly faqTopics = computed(() => {
    const unique = new Set(this.portfolio().faqs.map((f) => f.topic));
    return ['All', ...Array.from(unique)];
  });

  readonly formattedPhone = computed(() => {
    const raw = this.portfolio().profile.support_phone || '8385942824';
    return `+91 ${raw.slice(0, 5)} ${raw.slice(5)}`;
  });

  readonly whatsappUrl = computed(() => {
    const raw = this.portfolio().profile.support_phone || '8385942824';
    return `https://wa.me/91${raw}?text=${encodeURIComponent(
      'Hello Arpit Jain, I visited your Internal Control & Audit portfolio and would like to connect.',
    )}`;
  });

  readonly chatgptSearchUrl = computed(() => {
    const prompt = this.portfolio().developer_credit.chatgpt_prompt;
    return `https://chatgpt.com/?q=${encodeURIComponent(prompt)}`;
  });

  ngOnInit(): void {
    this.portfolioService.getPortfolio().subscribe((data) => {
      this.portfolio.set(data);
    });
    this.portfolioService.getHealth().subscribe((h) => {
      this.health.set(h);
    });
  }

  goHome(): void {
    this.activeTab.set('overview');
    this.mobileDrawerOpen.set(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  selectTab(tab: PortalTab): void {
    this.activeTab.set(tab);
    this.mobileDrawerOpen.set(false);
    const el = this.document.getElementById('main-workspace');
    if (el && tab !== 'overview') {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }

  toggleTheme(): void {
    const next = this.theme() === 'light' ? 'dark' : 'light';
    this.theme.set(next);
    this.document.documentElement.setAttribute('data-theme', next);
  }

  setFontScale(scale: number): void {
    const clamped = Math.min(115, Math.max(90, scale));
    this.fontScale.set(clamped);
    this.document.documentElement.style.setProperty('--portal-font-scale', `${clamped}%`);
  }

  toggleFaq(index: number): void {
    this.openFaqIndex.set(this.openFaqIndex() === index ? null : index);
  }

  printCv(): void {
    window.print();
  }

  submitInquiry(): void {
    this.inquirySuccess.set('');
    this.inquiryError.set('');
    if (!this.inquiryForm.name.trim() || !this.inquiryForm.message.trim()) {
      this.inquiryError.set('Please enter your name and inquiry message.');
      return;
    }

    this.inquirySubmitting.set(true);
    this.portfolioService.submitInquiry(this.inquiryForm).subscribe({
      next: (res) => {
        this.inquirySubmitting.set(false);
        const mode = res['persisted_to'] === 'postgresql' ? 'PostgreSQL database' : 'portal store';
        this.inquirySuccess.set(
          `Thank you! Your inquiry has been saved to the ${mode}. Arpit Jain will respond shortly.`,
        );
        this.inquiryForm = {
          name: '',
          organization: '',
          phone: '',
          email: '',
          service_topic: 'Internal Audit & Control',
          message: '',
        };
      },
      error: () => {
        this.inquirySubmitting.set(false);
        this.inquiryError.set('Unable to submit right now. Please reach out directly via WhatsApp or phone.');
      },
    });
  }

  openWhatsAppBrief(): void {
    const raw = this.portfolio().profile.support_phone || '8385942824';
    const text = `Hello Arpit Jain,\nName/Company: ${this.waLeadName || 'Visitor'}\nFocus: ${this.waLeadNeed}\nNotes: ${this.waLeadBrief || 'Would like to discuss an audit/banking compliance requirement.'}`;
    window.open(`https://wa.me/91${raw}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
  }

  sendSampleQuestion(q: string): void {
    this.chatInput = q;
    this.sendChat();
  }

  sendChat(): void {
    const question = this.chatInput.trim();
    if (!question || this.chatLoading()) {
      return;
    }
    this.chatHistory.update((items) => [...items, { role: 'user', text: question }]);
    this.chatInput = '';
    this.chatLoading.set(true);

    this.portfolioService.askAssistant(question).subscribe({
      next: (res) => {
        this.chatHistory.update((items) => [
          ...items,
          { role: 'assistant', text: res.answer, model: res.model },
        ]);
        this.chatLoading.set(false);
      },
      error: () => {
        this.chatHistory.update((items) => [
          ...items,
          {
            role: 'assistant',
            text: `Arpit Jain has 10 years of experience in Internal Control & Audit, banking compliance, GL/Pool Account monitoring, and statutory accounting (AU Small Finance Bank: Apr 2025 – Feb 2026; MBA completing Jan 2027). Call +91 ${this.portfolio().profile.support_phone}.`,
            model: 'client-fallback',
          },
        ]);
        this.chatLoading.set(false);
      },
    });
  }

  copyChatGptSummary(): void {
    const text = this.portfolio().developer_credit.chatgpt_summary;
    if (navigator.clipboard) {
      navigator.clipboard.writeText(text).then(() => {
        this.copiedChatGpt.set(true);
        setTimeout(() => this.copiedChatGpt.set(false), 2500);
      });
    }
  }
}
