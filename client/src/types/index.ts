export interface ApplicationItem {
  id: string;
  company_name: string;
  role_title: string;
  role_family: string;
  portal: string;
  stage: string;
  channel: string;
  resume_version: string;
  truth_match_score: number | null;
  truth_verdict: string | null;
  disqualifier_reasons: string[];
  notes: string;
  created_at: string;
}

export interface TrackerAnalytics {
  total_applications: number;
  by_stage: Record<string, number>;
  by_portal: Record<string, number>;
  by_channel: Record<string, number>;
  referral_conversion_rate: number;
  cold_conversion_rate: number;
}

export interface HardFilterCheck {
  rule: string;
  passed: boolean;
  detail: string;
}

export interface FitCheckResponse {
  verdict: string;
  match_percentage: number;
  shortlist_probability: number;
  hard_filters_passed: boolean;
  hard_filter_checks: HardFilterCheck[];
  matched_skills: string[];
  missing_required_skills: string[];
  missing_preferred_skills: string[];
  truthful_reasons: string[];
  action_items: string[];
}

export interface ConnectionItem {
  id: string;
  full_name: string;
  company_name: string;
  role_title: string;
  relationship_type: string;
  linkedin_url: string | null;
}

export interface ReferralOutreachItem {
  id: string;
  connection_id: string;
  application_id: string | null;
  target_role: string;
  status: string;
  replied: boolean;
  referred: boolean;
}

export interface ReferralAnalytics {
  total_outreach: number;
  total_replied: number;
  total_referred: number;
  reply_rate_pct: number;
  referral_rate_pct: number;
}

export interface JobPostingItem {
  id: string;
  company_name: string;
  title: string;
  role_family: string;
  source_portal: string;
  apply_url: string | null;
  location: string;
  min_yoe: number;
  max_yoe: number | null;
  allowed_grad_years: number[];
  required_skills: string[];
  preferred_skills: string[];
  is_crowdsourced: boolean;
  peer_apply_count: number;
  ghost_risk_score: number;
}

export interface CompanyDossierItem {
  id: string;
  name: string;
  domain: string | null;
  business_model: string | null;
  revenue_summary: string | null;
  employee_count: number | null;
  fresher_friendly_score: number | null;
  tech_stack: string[];
  workforce_breakdown: {
    experience_distribution?: Record<string, number>;
    gender_ratio?: Record<string, number>;
    top_skills?: string[];
    source_note?: string;
  };
  interview_experiences: {
    id: string;
    role_title: string;
    hiring_track: string;
    batch_year: number;
    verdict: string;
    difficulty: string;
    rounds: { round: string; focus: string }[];
    takeaways: string;
  }[];
  salary_reports: {
    id: string;
    role_title: string;
    experience_band: string;
    location: string;
    currency: string;
    base_annual: number;
    bonus_annual: number;
    equity_annual: number;
    role_reality_summary: string;
  }[];
}
