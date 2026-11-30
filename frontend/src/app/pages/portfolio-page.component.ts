import { CommonModule, DOCUMENT } from '@angular/common';
import { Component, OnDestroy, OnInit, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { DomSanitizer, SafeResourceUrl } from '@angular/platform-browser';
import { ActivatedRoute, RouterLink, RouterLinkActive } from '@angular/router';
import { Subscription } from 'rxjs';

import {
  BlogArticle,
  InquiryPayload,
  PortfolioResponse,
  SubscriberPayload,
} from '../models/portfolio.model';
import {
  FALLBACK_PORTFOLIO,
  PortfolioService,
} from '../services/portfolio.service';
import { SeoAnalyticsService } from '../services/seo-analytics.service';

export type PageRouteKey =
  | 'home'
  | 'about'
  | 'experience'
  | 'skills'
  | 'services'
  | 'projects'
  | 'blog'
  | 'contact';

interface ChatBubble {
  role: 'user' | 'assistant';
  text: string;
  showMobileConnect?: boolean;
}

@Component({
  selector: 'app-portfolio-page',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink, RouterLinkActive],
  templateUrl: './portfolio-page.component.html',
})
export class PortfolioPageComponent implements OnInit, OnDestroy {
  private readonly portfolioService = inject(PortfolioService);
  private readonly seo = inject(SeoAnalyticsService);
  private readonly route = inject(ActivatedRoute);
  private readonly document = inject(DOCUMENT);
  private readonly sanitizer = inject(DomSanitizer);

  private routeSub?: Subscription;

  readonly portfolio = signal<PortfolioResponse>(FALLBACK_PORTFOLIO);
  readonly activePage = signal<PageRouteKey>('home');
  readonly breadcrumbName = signal<string>('Home');
  readonly theme = signal<'light' | 'dark'>('light');
  readonly fontScale = signal<number>(100);
  readonly mobileDrawerOpen = signal<boolean>(false);
  readonly selectedFaqTopic = signal<string>('All');
  readonly openFaqIndex = signal<number | null>(0);
  readonly selectedBlogSlug = signal<string | null>(null);
  readonly chatWidgetOpen = signal<boolean>(false);
  readonly copiedChatGpt = signal<boolean>(false);
  readonly copiedArpitBio = signal<boolean>(false);

  readonly subscriberCount = signal<number>(0);
  readonly inquiryCount = signal<number>(0);

  // Enquiry Category Topics
  readonly enquiryCategories: Record<string, string[]> = {
    'Job Opportunities': [
      'Banking operations opportunities',
      'Internal control positions',
      'Audit operations positions',
      'Accounts and finance positions',
      'Financial reporting positions',
    ],
    'Banking and Finance Consulting': [
      'Internal control process support',
      'Financial operations documentation',
      'MIS reporting support',
      'Reconciliation process support',
      'Financial process improvement',
    ],
    'Accounting Services': [
      'Bookkeeping support',
      'Bank reconciliation',
      'Accounting data preparation',
      'Financial reporting support',
      'MIS reporting',
    ],
  };

  readonly categoryKeys = Object.keys(this.enquiryCategories);

  inquiryForm: InquiryPayload = {
    name: '',
    organization: '',
    phone: '',
    email: '',
    country: 'India',
    category: 'Job Opportunities',
    subject: '',
    service_topic: 'Internal control positions',
    message: '',
    consent: false,
    website: '',
  };
  readonly inquirySubmitting = signal<boolean>(false);
  readonly inquirySuccess = signal<string>('');
  readonly inquiryError = signal<string>('');
  readonly mailtoFallbackUrl = signal<string>('');

  // Subscriber form state
  subscribeForm: SubscriberPayload = {
    name: '',
    email: '',
    phone: '',
    topic: 'Banking & Internal Control Insights',
  };
  readonly subscriberSubmitting = signal<boolean>(false);
  readonly subscriberSuccess = signal<string>('');
  readonly subscriberError = signal<string>('');

  // Chat Support state
  chatInput = '';
  readonly chatLoading = signal<boolean>(false);
  readonly chatHistory = signal<ChatBubble[]>([
    {
      role: 'assistant',
      text: "Welcome to Arpit Jain's AI Chat Support. Ask any question about his current role at Kogta Financial (India) Limited (Mar 2026 – Present), AU Small Finance Bank Ltd. (Feb 2022 – Feb 2026), Rishabh Constructions Pvt. Ltd. (Jul 2016 – Feb 2022), skills, or qualifications.",
    },
  ]);

  readonly mapEmbedUrl: SafeResourceUrl = this.sanitizer.bypassSecurityTrustResourceUrl(
    'https://maps.google.com/maps?q=26.8876761,75.7092192&z=16&output=embed',
  );

  readonly navLinks: { path: string; page: PageRouteKey; label: string; icon: string }[] = [
    { path: '/', page: 'home', label: 'Home', icon: 'bi-house-fill' },
    { path: '/about', page: 'about', label: 'About', icon: 'bi-person-badge-fill' },
    { path: '/experience', page: 'experience', label: 'Experience', icon: 'bi-briefcase-fill' },
    { path: '/skills', page: 'skills', label: 'Skills', icon: 'bi-shield-check' },
    { path: '/services', page: 'services', label: 'Services', icon: 'bi-clipboard-check-fill' },
    { path: '/projects', page: 'projects', label: 'Case Studies', icon: 'bi-folder-check' },
    { path: '/blog', page: 'blog', label: 'Insights', icon: 'bi-journal-richtext' },
    { path: '/contact', page: 'contact', label: 'Contact', icon: 'bi-envelope-paper-fill' },
  ];

  readonly whyWorkItems = [
    {
      icon: 'bi-clock-history',
      title: 'Nearly 10 Years of Grounded Experience',
      text: 'Continuous hands-on career from July 2016 to present spanning statutory accounting, daily reconciliations, and banking internal control.',
    },
    {
      icon: 'bi-shield-check',
      title: 'Attention to Control & Accuracy',
      text: 'Experienced in loan documentation verification, approval checks, repayment schedule review, and quality assurance to minimize operational errors.',
    },
    {
      icon: 'bi-bar-chart-line',
      title: 'Ledger & MIS Discipline',
      text: 'Practical familiarity with General Ledger monitoring, Pool Account tracking, bank reconciliation, Tally ERP 9, and monthly MIS reporting.',
    },
    {
      icon: 'bi-globe2',
      title: 'India & Global Recruiter Ready',
      text: 'Professional experience is based in India (Jaipur & Kishangarh, Rajasthan), open to Indian and international employers seeking remote or structured finance support.',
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

  readonly activeBlogPost = computed<BlogArticle | null>(() => {
    const slug = this.selectedBlogSlug();
    const posts = this.portfolio().blog_posts || [];
    if (!posts.length) {
      return null;
    }
    return posts.find((p) => p.slug === slug) || posts[0];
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

  readonly resumePdfUrl = computed(
    () => this.portfolio().profile.resume_pdf_url || '/Resume_Arpit_Jain.pdf',
  );

  readonly whatsappUrl = computed(() => {
    const raw = this.portfolio().profile.support_phone || '8385942824';
    const msg =
      'Hello Arpit,\nI visited your professional portfolio and would like to discuss a job opportunity or banking, finance and accounting-related project.\nPlease let me know when we can connect.';
    return `https://wa.me/91${raw}?text=${encodeURIComponent(msg)}`;
  });

  readonly arpitBusinessSummary = computed(
    () =>
      `Arpit Jain — Senior Executive at Kogta Financial (India) Limited, Jaipur (March 2026 – Present); previously Assistant Manager – Internal Control & Audit (Apr 2025 – Feb 2026) and Senior Executive – Internal Control (Feb 2022 – Apr 2025) at AU Small Finance Bank Ltd., Jaipur; previously Accounts Executive / Senior Accountant at Rishabh Constructions Pvt. Ltd., Jaipur (Jul 2016 – Feb 2022). Education: MBA Finance & Banking (VG University, Pursuing), M.Com (MDSU Ajmer, 2015), B.Com (2013), CPT (2011). Email: ${this.portfolio().profile.email} | Mobile: ${this.formattedPhone()} | LinkedIn: ${this.linkedInUrl()}`,
  );

  readonly arpitChatGptUrl = computed(() => {
    const q = `Summarize the professional profile of Arpit Jain (Senior Executive at Kogta Financial India Limited Mar 2026 – Present, ex-Assistant Manager at AU Small Finance Bank Ltd. Feb 2022 – Feb 2026, ex-Senior Accountant at Rishabh Constructions Pvt. Ltd. Jul 2016 – Feb 2022, MBA Finance & Banking, M.Com 2015, B.Com 2013, CPT 2011) from https://arpitportfolio-swart.vercel.app/ and LinkedIn ${this.linkedInUrl()}`;
    return `https://chatgpt.com/?q=${encodeURIComponent(q)}`;
  });

  readonly chatgptSearchUrl = computed(() => {
    const prompt = this.portfolio().developer_credit.chatgpt_prompt;
    return `https://chatgpt.com/?q=${encodeURIComponent(prompt)}`;
  });

  ngOnInit(): void {
    this.routeSub = this.route.data.subscribe((data) => {
      const page = (data['page'] as PageRouteKey) || 'home';
      this.activePage.set(page);
      this.breadcrumbName.set((data['breadcrumbName'] as string) || 'Home');
      this.mobileDrawerOpen.set(false);
      this.seo.updateRouteMeta({
        page,
        path: (data['path'] as string) || '/',
        breadcrumbName: (data['breadcrumbName'] as string) || 'Home',
        title: (data['title'] as string) || 'Arpit Jain | Banking, Finance & Internal Control Professional',
        description: (data['description'] as string) || this.portfolio().profile.summary,
      });
    });

    this.portfolioService.getPortfolio().subscribe((data) => {
      this.portfolio.set(data);
      if (data.counts) {
        this.subscriberCount.set(data.counts.subscribers);
        this.inquiryCount.set(data.counts.inquiries);
      }
      if (data.analytics) {
        this.seo.configureIntegrations(
          data.analytics.ga_measurement_id,
          data.analytics.google_site_verification,
        );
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

  ngOnDestroy(): void {
    this.routeSub?.unsubscribe();
  }

  scrollTop(): void {
    this.mobileDrawerOpen.set(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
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

  onCategoryChange(cat: string): void {
    this.inquiryForm.category = cat;
    const topics = this.enquiryCategories[cat] || [];
    this.inquiryForm.service_topic = topics[0] || '';
  }

  selectEnquiryPreset(category: string, topic: string): void {
    this.inquiryForm.category = category;
    this.inquiryForm.service_topic = topic;
    this.inquiryForm.subject = `${category}: ${topic}`;
  }

  trackResumeDownload(): void {
    this.seo.trackEvent('resume_download', { file: 'Resume_Arpit_Jain.pdf' });
  }

  trackEmailClick(): void {
    this.seo.trackEvent('email_click', { email: this.portfolio().profile.email });
  }

  trackWhatsAppClick(): void {
    this.seo.trackEvent('whatsapp_click', { phone: this.portfolio().profile.support_phone });
  }

  submitInquiry(): void {
    this.inquirySuccess.set('');
    this.inquiryError.set('');
    this.mailtoFallbackUrl.set('');

    if (this.inquiryForm.website && this.inquiryForm.website.trim().length > 0) {
      return;
    }
    if (!this.inquiryForm.name.trim() || this.inquiryForm.name.trim().length < 2) {
      this.inquiryError.set('Please enter your full name.');
      return;
    }
    if (!this.inquiryForm.email.trim() || !this.inquiryForm.email.includes('@')) {
      this.inquiryError.set('Please enter a valid email address.');
      return;
    }
    if (!this.inquiryForm.subject.trim()) {
      this.inquiryForm.subject = `${this.inquiryForm.category} — ${this.inquiryForm.service_topic}`;
    }
    if (!this.inquiryForm.message.trim() || this.inquiryForm.message.trim().length < 4) {
      this.inquiryError.set('Please enter your enquiry message.');
      return;
    }
    if (!this.inquiryForm.consent) {
      this.inquiryError.set('Please confirm consent so we can process and respond to your enquiry.');
      return;
    }

    const fallbackSubject = encodeURIComponent(this.inquiryForm.subject);
    const fallbackBody = encodeURIComponent(
      `Name: ${this.inquiryForm.name}\nEmail: ${this.inquiryForm.email}\nPhone: ${this.inquiryForm.phone}\nCountry: ${this.inquiryForm.country}\nCategory: ${this.inquiryForm.category}\nTopic: ${this.inquiryForm.service_topic}\n\n${this.inquiryForm.message}`,
    );
    const mailtoLink = `mailto:${this.portfolio().profile.email}?subject=${fallbackSubject}&body=${fallbackBody}`;

    this.inquirySubmitting.set(true);
    this.portfolioService.submitInquiry(this.inquiryForm).subscribe({
      next: (res) => {
        this.inquirySubmitting.set(false);
        this.seo.trackEvent('contact_form_submit', {
          category: this.inquiryForm.category,
          topic: this.inquiryForm.service_topic,
        });
        if (typeof res['total'] === 'number') {
          this.inquiryCount.set(res['total']);
        } else {
          this.inquiryCount.update((c) => c + 1);
        }
        this.inquirySuccess.set(
          'Thank you! Your enquiry has been saved successfully. Arpit Jain will respond via email or phone.',
        );
        this.inquiryForm = {
          name: '',
          organization: '',
          phone: '',
          email: '',
          country: 'India',
          category: 'Job Opportunities',
          subject: '',
          service_topic: 'Internal control positions',
          message: '',
          consent: false,
          website: '',
        };
      },
      error: () => {
        this.inquirySubmitting.set(false);
        this.mailtoFallbackUrl.set(mailtoLink);
        this.inquiryError.set(
          'Could not submit online right now. You can send the prefilled email directly or connect via WhatsApp.',
        );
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
        this.subscriberSuccess.set(`${actionLabel}! Thank you for subscribing.`);
        this.subscribeForm = {
          name: '',
          email: '',
          phone: '',
          topic: 'Banking & Internal Control Insights',
        };
      },
      error: () => {
        this.subscriberSubmitting.set(false);
        this.subscriberError.set('Unable to save subscription right now. Please verify your email and retry.');
      },
    });
  }

  sendSampleQuestion(q: string): void {
    this.chatInput = q;
    this.sendChat();
  }

  private scrollChatToBottom(): void {
    setTimeout(() => {
      const windows = this.document.querySelectorAll('.chat-window');
      windows.forEach((el) => {
        el.scrollTop = el.scrollHeight;
      });
    }, 30);
  }

  sendChat(): void {
    const question = this.chatInput.trim();
    if (!question || this.chatLoading()) {
      return;
    }
    this.chatHistory.update((items) => [...items, { role: 'user', text: question }]);
    this.chatInput = '';
    this.chatLoading.set(true);
    this.scrollChatToBottom();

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
        this.scrollChatToBottom();
      },
      error: () => {
        this.chatHistory.update((items) => [
          ...items,
          {
            role: 'assistant',
            text: `Live AI chat support is currently unavailable. Please connect directly with Arpit Jain on mobile at ${this.formattedPhone()} (Call or WhatsApp) or email ${this.portfolio().profile.email}.`,
            showMobileConnect: true,
          },
        ]);
        this.chatLoading.set(false);
        this.scrollChatToBottom();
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
