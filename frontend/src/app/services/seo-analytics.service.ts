import { DOCUMENT } from '@angular/common';
import { Injectable, inject } from '@angular/core';
import { Meta, Title } from '@angular/platform-browser';

declare global {
  interface Window {
    dataLayer?: unknown[];
    gtag?: (...args: unknown[]) => void;
  }
}

export interface RouteSeoMeta {
  page: string;
  title: string;
  description: string;
  path: string;
  breadcrumbName: string;
}

@Injectable({ providedIn: 'root' })
export class SeoAnalyticsService {
  private readonly title = inject(Title);
  private readonly meta = inject(Meta);
  private readonly document = inject(DOCUMENT);

  private gaLoaded = false;
  private gaId = '';

  configureIntegrations(gaMeasurementId?: string, googleSiteVerification?: string): void {
    const cleanVerif = (googleSiteVerification || '').trim();
    if (cleanVerif) {
      const existing = this.document.querySelector('meta[name="google-site-verification"]');
      if (!existing) {
        this.meta.updateTag({ name: 'google-site-verification', content: cleanVerif });
      }
    }

    const cleanGa = (gaMeasurementId || '').trim();
    if (cleanGa && /^G-[A-Z0-9]+$/i.test(cleanGa) && !this.gaLoaded) {
      this.gaId = cleanGa;
      this.loadGtag(cleanGa);
    }
  }

  private loadGtag(measurementId: string): void {
    this.gaLoaded = true;
    const script = this.document.createElement('script');
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(measurementId)}`;
    this.document.head.appendChild(script);

    window.dataLayer = window.dataLayer || [];
    window.gtag = (...args: unknown[]) => {
      window.dataLayer?.push(args);
    };
    window.gtag('js', new Date());
    window.gtag('config', measurementId, { anonymize_ip: true });
  }

  updateRouteMeta(seo: RouteSeoMeta): void {
    const baseUrl = 'https://arpitportfolio-swart.vercel.app';
    const fullUrl = seo.path === '/' ? `${baseUrl}/` : `${baseUrl}${seo.path}`;

    this.title.setTitle(seo.title);
    this.meta.updateTag({ name: 'description', content: seo.description });
    this.meta.updateTag({ property: 'og:title', content: seo.title });
    this.meta.updateTag({ property: 'og:description', content: seo.description });
    this.meta.updateTag({ property: 'og:url', content: fullUrl });
    this.meta.updateTag({ name: 'twitter:title', content: seo.title });
    this.meta.updateTag({ name: 'twitter:description', content: seo.description });

    const canonical = this.document.querySelector('link[rel="canonical"]') as HTMLLinkElement | null;
    if (canonical) {
      canonical.href = fullUrl;
    }

    this.updateBreadcrumbSchema(seo, fullUrl, baseUrl);
    this.trackEvent('page_view', { page_path: seo.path, page_title: seo.title });
  }

  private updateBreadcrumbSchema(seo: RouteSeoMeta, fullUrl: string, baseUrl: string): void {
    const id = 'dynamic-breadcrumb-ld';
    let script = this.document.getElementById(id) as HTMLScriptElement | null;
    if (seo.path === '/') {
      if (script) {
        script.remove();
      }
      return;
    }
    if (!script) {
      script = this.document.createElement('script');
      script.id = id;
      script.type = 'application/ld+json';
      this.document.head.appendChild(script);
    }
    script.textContent = JSON.stringify({
      '@context': 'https://schema.org',
      '@type': 'BreadcrumbList',
      itemListElement: [
        { '@type': 'ListItem', position: 1, name: 'Home', item: `${baseUrl}/` },
        { '@type': 'ListItem', position: 2, name: seo.breadcrumbName, item: fullUrl },
      ],
    });
  }

  trackEvent(eventName: string, params: Record<string, unknown> = {}): void {
    if (this.gaLoaded && this.gaId && typeof window.gtag === 'function') {
      window.gtag('event', eventName, params);
    }
  }
}
