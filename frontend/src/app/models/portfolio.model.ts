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
  tagline: string;
  summary: string;
  experience_years: string;
  location: string;
  address?: string;
  google_maps_url?: string;
  linkedin_url?: string;
  map_coordinates?: string;
  support_phone: string;
  email: string;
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
  education: EducationCredential[];
  faqs: FAQItem[];
  developer_credit: DeveloperCredit;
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

export interface SubscriberPayload {
  name: string;
  email: string;
  phone: string;
  topic: string;
}

export interface InquiryPayload {
  name: string;
  organization: string;
  phone: string;
  email: string;
  service_topic: string;
  message: string;
}

export interface ChatResponse {
  question: string;
  answer: string;
  llm_available: boolean;
  support_phone?: string;
}
