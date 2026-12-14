from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.domain import (
    Application,
    Company,
    Connection,
    InterviewExperience,
    JobPosting,
    ReferralOutreach,
    SalaryReport,
)


def seed_demo_data_if_empty(db: Session) -> None:
    """Populate initial demo records when database is empty so UI templates work out of the box."""
    existing_company = db.scalar(select(Company).limit(1))
    if existing_company is not None:
        return

    razorpay = Company(
        name="Razorpay",
        domain="razorpay.com",
        business_model="B2B Fintech Payment Gateway, Banking (RazorpayX) & Lending",
        revenue_summary="Earns transaction MDR fees (1.8%–2.5%), SaaS payroll/banking subscriptions, and merchant lending spread.",
        employee_count=3200,
        fresher_friendly_score=84.0,
        tech_stack=["Go", "PHP", "Java", "React", "Kubernetes", "Kafka", "MySQL", "AWS"],
        workforce_breakdown={
            "experience_distribution": {
                "0-1 yrs": 18,
                "1-3 yrs": 36,
                "3-6 yrs": 31,
                "6+ yrs": 15,
            },
            "gender_ratio": {"male": 69, "female": 31},
            "top_skills": ["Go", "React", "Microservices", "AWS", "Payments"],
            "source_note": "Sample starter dataset (replace with verified filings/community reports)",
        },
    )
    zerodha = Company(
        name="Zerodha",
        domain="zerodha.com",
        business_model="Bootstrapped Retail Brokerage & Fintech Ecosystem (Kite, Coin)",
        revenue_summary="Brokerage on F&O trades, AMC fees, and interest on float; zero VC burn, highly profitable.",
        employee_count=1250,
        fresher_friendly_score=68.0,
        tech_stack=["Go", "Python", "Vue.js", "PostgreSQL", "ClickHouse", "Redis", "Linux"],
        workforce_breakdown={
            "experience_distribution": {
                "0-1 yrs": 12,
                "1-3 yrs": 30,
                "3-6 yrs": 38,
                "6+ yrs": 20,
            },
            "gender_ratio": {"male": 74, "female": 26},
            "top_skills": ["Go", "Python", "PostgreSQL", "FOSS", "Low-Latency Systems"],
            "source_note": "Sample starter dataset (replace with verified filings/community reports)",
        },
    )
    db.add_all([razorpay, zerodha])
    db.flush()

    job_1 = JobPosting(
        company_id=razorpay.id,
        title="SDE-1 (Backend Payments)",
        role_family="Backend",
        source_portal="Company Career Portal",
        apply_url="https://razorpay.com/jobs/",
        location="Bengaluru",
        min_yoe=0.0,
        max_yoe=2.0,
        allowed_grad_years=[2024, 2025, 2026],
        required_skills=["Go", "SQL", "REST APIs", "Data Structures"],
        preferred_skills=["Kafka", "Redis", "Docker"],
        required_degrees=["B.Tech", "B.E", "MCA"],
        min_cgpa=7.0,
        is_crowdsourced=False,
        peer_apply_count=47,
        ghost_risk_score=8.0,
    )
    job_2 = JobPosting(
        company_id=zerodha.id,
        title="Junior Full-Stack Engineer (FOSS & Internal Tools)",
        role_family="Full-Stack",
        source_portal="Crowdsourced (Peer Shared)",
        apply_url="https://zerodha.tech/",
        location="Bengaluru / Hybrid",
        min_yoe=0.0,
        max_yoe=2.0,
        allowed_grad_years=[2023, 2024, 2025],
        required_skills=["Python", "PostgreSQL", "JavaScript", "Linux"],
        preferred_skills=["Go", "Vue.js", "Redis"],
        required_degrees=["B.Tech", "B.E", "B.Sc"],
        is_crowdsourced=True,
        peer_apply_count=63,
        ghost_risk_score=5.0,
    )
    db.add_all([job_1, job_2])
    db.flush()

    app_1 = Application(
        job_id=job_1.id,
        company_name="Razorpay",
        role_title="SDE-1 (Backend Payments)",
        role_family="Backend",
        portal="Company Career Portal",
        stage="OA / Screening",
        channel="Referral",
        resume_version="v2_backend_go",
        truth_match_score=84.0,
        truth_verdict="Strong Match (Apply)",
        notes="Referred by college senior; HackerRank OA received in 4 days.",
    )
    app_2 = Application(
        job_id=job_2.id,
        company_name="Zerodha",
        role_title="Junior Full-Stack Engineer",
        role_family="Full-Stack",
        portal="LinkedIn",
        stage="Applied",
        channel="Cold Apply",
        resume_version="v1_fullstack",
        truth_match_score=76.0,
        truth_verdict="Borderline / Stretch (Use Referral)",
        notes="Attached FOSS GitHub contributions link.",
    )
    app_3 = Application(
        company_name="Atlassian",
        role_title="Software Engineer New Grad",
        role_family="Backend",
        portal="Naukri",
        stage="Rejected",
        channel="Cold Apply",
        resume_version="v1_fullstack",
        truth_match_score=41.0,
        truth_verdict="Ineligible (Hard Reject Risk)",
        disqualifier_reasons=["JD strictly requires 2026 pass-outs only"],
        notes="Auto-rejected within 12 hours — confirmed batch filter.",
    )
    db.add_all([app_1, app_2, app_3])
    db.flush()

    conn_1 = Connection(
        full_name="Ananya Verma",
        company_name="Razorpay",
        role_title="Senior Software Engineer",
        relationship_type="College Alumni",
        linkedin_url="https://linkedin.com/in/example-ananya",
    )
    conn_2 = Connection(
        full_name="Rohan Mehta",
        company_name="Zerodha",
        role_title="Backend Engineer",
        relationship_type="2nd-Degree",
        linkedin_url="https://linkedin.com/in/example-rohan",
    )
    db.add_all([conn_1, conn_2])
    db.flush()

    ref_1 = ReferralOutreach(
        connection_id=conn_1.id,
        application_id=app_1.id,
        target_role="SDE-1 (Backend Payments)",
        status="Referred",
        replied=True,
        referred=True,
    )
    ref_2 = ReferralOutreach(
        connection_id=conn_2.id,
        application_id=app_2.id,
        target_role="Junior Full-Stack Engineer",
        status="Messaged",
        replied=False,
        referred=False,
    )
    db.add_all([ref_1, ref_2])

    exp_1 = InterviewExperience(
        company_id=razorpay.id,
        role_title="SDE-1 (Backend)",
        hiring_track="On-Campus",
        batch_year=2025,
        verdict="Selected",
        difficulty="Medium-Hard",
        rounds=[
            {
                "round": "Round 1: Online Assessment (90m)",
                "focus": "2 DSA (Graphs, Sliding Window) + 10 CS Fundamentals MCQs",
            },
            {
                "round": "Round 2: Machine Coding / LLD (75m)",
                "focus": "Design an In-Memory Rate Limiter with clean extensible interfaces",
            },
            {
                "round": "Round 3: Hiring Manager + Culture",
                "focus": "Concurrency edge cases, DB indexing, past project ownership",
            },
        ],
        takeaways="Clean runnable code in LLD matters more than fancy frameworks; explain trade-offs clearly.",
    )
    sal_1 = SalaryReport(
        company_id=razorpay.id,
        role_title="SDE-1 (Backend)",
        experience_band="0-1 YoE (Fresher)",
        location="Bengaluru",
        currency="INR",
        base_annual=1800000,
        bonus_annual=200000,
        equity_annual=400000,
        role_reality_summary="Owns payment webhook retries, settlement microservices, and participates in weekly on-call rotation.",
    )
    sal_2 = SalaryReport(
        company_id=zerodha.id,
        role_title="Junior Full-Stack Engineer",
        experience_band="0-1 YoE (Fresher)",
        location="Bengaluru",
        currency="INR",
        base_annual=1600000,
        bonus_annual=150000,
        equity_annual=0,
        role_reality_summary="High autonomy, small teams, strong emphasis on open-source tooling and PostgreSQL performance.",
    )
    db.add_all([exp_1, sal_1, sal_2])
    db.commit()
