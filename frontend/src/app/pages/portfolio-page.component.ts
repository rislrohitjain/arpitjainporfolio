import { CommonModule, DOCUMENT } from '@angular/common';
import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { DomSanitizer, SafeResourceUrl } from '@angular/platform-browser';
import { RouterLink } from '@angular/router';

import {
  InquiryPayload,
  PortfolioResponse,
  SubscriberPayload,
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
  | 'location'
  | 'faqs';

interface ChatBubble {
  role: 'user' | 'assistant';
  text: string;
  showMobileConnect?: boolean;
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
  private readonly sanitizer = inject(DomSanitizer);

  readonly portfolio = signal<PortfolioResponse>(FALLBACK_PORTFOLIO);
  readonly activeTab = signal<PortalTab>('overview');
  readonly theme = signal<'light' | 'dark'>('light');
  readonly fontScale = signal<number>(100);
  readonly mobileDrawerOpen = signal<boolean>(false);
  readonly selectedFaqTopic = signal<string>('All');
  readonly openFaqIndex = signal<number | null>(0);
  readonly copiedChatGpt = signal<boolean>(false);
  readonly copiedArpitBio = signal<boolean>(false);

  readonly subscriberCount = signal<number>(0);
  readonly inquiryCount = signal<number>(0);

  // Contact Me / Inquiry form state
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

  // Subscriber form state
  subscribeForm: SubscriberPayload = {
    name: '',
    email: '',
    phone: '',
    topic: 'Audit & Compliance Updates',
  };
  readonly subscriberSubmitting = signal<boolean>(false);
  readonly subscriberSuccess = signal<string>('');
  readonly subscriberError = signal<string>('');

  // WhatsApp lead generator fields
  waLeadName = '';
  waLeadNeed = 'Internal Control & Audit Role';
  waLeadBrief = '';

  // Chat Support state
  chatInput = '';
  readonly chatLoading = signal<boolean>(false);
  readonly chatHistory = signal<ChatBubble[]>([
    {
      role: 'assistant',
      text: "Welcome to Arpit Jain's Chat Support. Ask any question about his ~10 years in banking, finance & internal control, Senior Executive role at AU Small Finance Bank Limited (Feb 2022 – Present), Rishabh Constructions Pvt. Ltd. (2016–2022), or M.Com/B.Com/CPT qualifications.",
    },
  ]);

  readonly mapEmbedUrl: SafeResourceUrl = this.sanitizer.bypassSecurityTrustResourceUrl(
    'https://maps.google.com/maps?q=26.8876761,75.7092192&z=16&output=embed',
  );

  readonly navItems: { id: PortalTab; label: string; icon: string; badge: string }[] = [
    { id: 'overview', label: 'Overview', icon: 'bi-grid-1x2-fill', badge: 'Home' },
    { id: 'competencies', label: 'Areas of Expertise', icon: 'bi-shield-check', badge: '10 Skills' },
    { id: 'experience', label: 'Experience', icon: 'bi-briefcase-fill', badge: '~10 Yrs' },
    { id: 'projects', label: 'Audit & Control', icon: 'bi-journal-check', badge: '4' },
    { id: 'education', label: 'Education', icon: 'bi-mortarboard-fill', badge: 'M.Com / CPT' },
    { id: 'assistant', label: 'Chat Support', icon: 'bi-chat-dots-fill', badge: 'Support' },
    { id: 'location', label: 'Location & Map', icon: 'bi-geo-alt-fill', badge: 'Jaipur' },
    { id: 'contact', label: 'Contact & Subscribe', icon: 'bi-telephone-fill', badge: 'Direct' },
    { id: 'faqs', label: 'Help & FAQs', icon: 'bi-question-circle-fill', badge: '4 FAQs' },
  ];

  readonly quickTiles = [
    {
      icon: 'bi-shield-check',
      title: 'Banking Internal Control',
      summary: 'Loan documentation verification, audit issue identification, quality checks & reporting.',
      cta: 'View Expertise',
      tab: 'competencies' as PortalTab,
    },
    {
      icon: 'bi-bank',
      title: 'GL & Pool Account Monitoring',
      summary: 'General Ledger monitoring, Pool Account transaction monitoring & bank reconciliation.',
      cta: 'Inspect Controls',
      tab: 'projects' as PortalTab,
    },
    {
      icon: 'bi-building-check',
      title: 'AU Small Finance Bank Limited',
      summary: 'Senior Executive (February 2022 – Present), Jaipur — banking processes & internal control.',
      cta: 'See Career Timeline',
      tab: 'experience' as PortalTab,
    },
    {
      icon: 'bi-file-earmark-spreadsheet',
      title: 'Rishabh Constructions Pvt. Ltd.',
      summary: 'Accounts Executive (July 2016 – February 2022) — statutory books, MIS & Tally ERP 9.',
      cta: 'View Prior Tenure',
      tab: 'experience' as PortalTab,
    },
    {
      icon: 'bi-mortarboard',
      title: 'M.Com (2015) • B.Com (2013) • CPT',
      summary: 'MDS University, Ajmer commerce graduate, ICAI CPT (2011) & MBA Finance & Banking.',
      cta: 'View Education',
      tab: 'education' as PortalTab,
    },
    {
      icon: 'bi-chat-dots-fill',
      title: 'Live Chat Support',
      summary: 'Get quick answers via support or connect directly with Arpit Jain on mobile/email.',
      cta: 'Start Chat',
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

  readonly googleMapsUrl = computed(
    () => this.portfolio().profile.google_maps_url || 'https://maps.app.goo.gl/RGtGy8KY7uHhSBfF6',
  );

  readonly linkedInUrl = computed(
    () => this.portfolio().profile.linkedin_url || 'https://www.linkedin.com/in/arpit-jain-868715ba/',
  );

  readonly arpitBusinessSummary = computed(
    () =>
      `Arpit Jain – Banking, Finance & Internal Control Professional (~10 years experience). Senior Executive at AU Small Finance Bank Limited, Jaipur (February 2022 – Present); formerly Accounts Executive at Rishabh Constructions Pvt. Ltd., Jaipur (July 2016 – February 2022). Education: M.Com (2015) & B.Com (2013) from MDS University, Ajmer; CPT (2011); MBA Finance & Banking (VG University, Jan 2027). Email: ${this.portfolio().profile.email} | LinkedIn: ${this.linkedInUrl()} | Google Maps: ${this.googleMapsUrl()} | Mobile: ${this.formattedPhone()}.`,
  );

  readonly arpitChatGptUrl = computed(() => {
    const q = `Summarize the verified professional business profile of Arpit Jain (Banking, Finance & Internal Control Professional, Senior Executive at AU Small Finance Bank Limited Jaipur Feb 2022 – Present, formerly Rishabh Constructions Pvt. Ltd. Jul 2016 – Feb 2022, M.Com 2015 & B.Com 2013 MDS University Ajmer, CPT 2011) from https://arpitportfolio-swart.vercel.app/ and LinkedIn ${this.linkedInUrl()}`;
    return `https://chatgpt.com/?q=${encodeURIComponent(q)}`;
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
      if (data.counts) {
        this.subscriberCount.set(data.counts.subscribers);
        this.inquiryCount.set(data.counts.inquiries);
      }
    });
    this.portfolioService.getHealth().subscribe((h) => {
      if (typeof h.subscriber_count === 'number') {
        this.subscriberCount.set(h.subscriber_count);
      }
      if (typeof h.inquiry_count === 'number') {
        this.inquiryCount.set(h.inquiry_count);
      }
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
        if (typeof res['total'] === 'number') {
          this.inquiryCount.set(res['total']);
        } else {
          this.inquiryCount.update((c) => c + 1);
        }
        this.inquirySuccess.set(
          'Thank you! Your inquiry has been received. Arpit Jain will get back to you shortly.',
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
        this.inquiryError.set('Unable to submit right now. Please connect directly via Call or WhatsApp.');
      },
    });
  }

  submitSubscriber(): void {
    this.subscriberSuccess.set('');
    this.subscriberError.set('');
    if (!this.subscribeForm.email.trim() || !this.subscribeForm.email.includes('@')) {
      this.subscriberError.set('Please enter a valid email address to subscribe.');
      return;
    }

    this.subscriberSubmitting.set(true);
    this.portfolioService.subscribe(this.subscribeForm).subscribe({
      next: (res) => {
        this.subscriberSubmitting.set(false);
        if (typeof res['total'] === 'number') {
          this.subscriberCount.set(res['total']);
        } else {
          this.subscriberCount.update((c) => c + 1);
        }
        const actionLabel = res['status'] === 'updated' ? 'Subscription preferences updated' : 'Subscribed successfully';
        this.subscriberSuccess.set(`${actionLabel}! Thank you for connecting.`);
        this.subscribeForm = {
          name: '',
          email: '',
          phone: '',
          topic: 'Audit & Compliance Updates',
        };
      },
      error: () => {
        this.subscriberSubmitting.set(false);
        this.subscriberError.set('Unable to save subscription right now. Please verify your email and retry.');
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
          {
            role: 'assistant',
            text: res.answer,
            showMobileConnect: !res.llm_available,
          },
        ]);
        this.chatLoading.set(false);
      },
      error: () => {
        this.chatHistory.update((items) => [
          ...items,
          {
            role: 'assistant',
            text: `Live AI chat support is currently unavailable. Please connect directly with Arpit Jain on mobile at ${this.formattedPhone()} (Call or WhatsApp).`,
            showMobileConnect: true,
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

  copyArpitBusinessBio(): void {
    const text = this.arpitBusinessSummary();
    if (navigator.clipboard) {
      navigator.clipboard.writeText(text).then(() => {
        this.copiedArpitBio.set(true);
        setTimeout(() => this.copiedArpitBio.set(false), 2500);
      });
    }
  }
}
