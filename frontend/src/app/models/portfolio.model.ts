export interface ProfileHighlight {
  title: string;
  subtitle: string;
  detail: string;
  badge: string;
  target_tab: string;
}

export interface ProfileStat {
  value: string;
  label: string;
}

export interface PortfolioProfile {
  id: number;
  full_name: string;
  headline: string;
  positioning?: string;
  tagline: string;
  summary: string;
  biography?: string;
  experience_years: string;
  location: string;
  work_location?: string;
  address?: string;
  google_maps_url?: string;
  linkedin_url?: string;
  linkedin_headline?: string;
  languages?: string[];
  map_coordinates?: string;
  support_phone: string;
  email: string;
  resume_pdf_url?: string;
  opportunities?: string;
  highlights: ProfileHighlight[];
  stats: ProfileStat[];
}

export interface CoreCompetency {
  id?: number;
  category: string;
  title: string;
  description: string;
  proficiency: number;
  keywords: string[];
  icon: string;
}

export interface ExperienceItem {
  id?: number;
  role: string;
  organization: string;
  period: string;
  location: string;
  employment_type: string;
  summary: string;
  achievements: string[];
  tags: string[];
}

export interface AuditEngagement {
  id?: number;
  code: string;
  title: string;
  domain: string;
  impact_metric: string;
  summary: string;
  deliverables: string[];
  tools: string[];
}

export interface ServiceOffering {
  title: string;
  category: string;
  description: string;
  topics: string[];
}

export interface BlogArticle {
  slug: string;
  title: string;
  category: string;
  read_time: string;
  summary: string;
  content: string;
}

export interface EducationCredential {
  id?: number;
  degree: string;
  institution: string;
  specialization: string;
  status: string;
  timeline: string;
  details: string;
}

export interface FAQItem {
  id?: number;
  topic: string;
  question: string;
  answer: string;
}

export interface DeveloperCredit {
  name: string;
  title: string;
  location: string;
  portfolio_url: string;
  phone: string;
  email: string;
  github: string;
  linkedin: string;
  chatgpt_summary: string;
  chatgpt_prompt: string;
}

export interface PortfolioResponse {
  storage_mode: string;
  db_name?: string;
  counts?: {
    subscribers: number;
    inquiries: number;
  };
  profile: PortfolioProfile;
  competencies: CoreCompetency[];
  experiences: ExperienceItem[];
  projects: AuditEngagement[];
  services?: ServiceOffering[];
  service_disclaimer?: string;
  blog_posts?: BlogArticle[];
  education: EducationCredential[];
  faqs: FAQItem[];
  developer_credit: DeveloperCredit;
  analytics?: {
    ga_measurement_id?: string;
    google_site_verification?: string;
  };
}

export interface HealthResponse {
  status: string;
  db_type: string;
  db_name: string;
  postgres_connected: boolean;
  ollama_model: string;
  support_phone: string;
  subscriber_count?: number;
  inquiry_count?: number;
}

export interface InquiryPayload {
  name: string;
  organization: string;
  phone: string;
  email: string;
  country: string;
  category: string;
  subject: string;
  service_topic: string;
  message: string;
  consent: boolean;
  website?: string;
}

export interface SubscriberPayload {
  name: string;
  email: string;
  phone: string;
  topic: string;
}

export interface ChatResponse {
  question: string;
  answer: string;
  llm_available: boolean;
  support_phone?: string;
}
