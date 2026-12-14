import re

from app.schemas.common import TruthVerdict
from app.schemas.truth_engine import (
    CandidateProfileInput,
    FitCheckResponse,
    HardFilterCheck,
    JobRequirementsInput,
)


def _normalize(items: list[str]) -> dict[str, str]:
    """Map normalized lowercase token to original display label."""
    return {item.strip().lower(): item.strip() for item in items if item.strip()}


def _text_contains_skill(text_lower: str, skill_lower: str) -> bool:
    return bool(
        re.search(rf"(?<![a-z0-9]){re.escape(skill_lower)}(?![a-z0-9])", text_lower)
    )


def evaluate_candidate_fit(
    candidate: CandidateProfileInput, job: JobRequirementsInput
) -> FitCheckResponse:
    """Run Layer-1 deterministic hard eligibility gates followed by Layer-2 skill match."""
    hard_checks: list[HardFilterCheck] = []
    reasons: list[str] = []
    actions: list[str] = []

    # 1. Graduation / Passed-out Batch Check
    if job.allowed_grad_years:
        grad_ok = candidate.graduation_year in job.allowed_grad_years
        allowed_str = ", ".join(str(y) for y in sorted(job.allowed_grad_years))
        detail = (
            f"Candidate batch {candidate.graduation_year} matches allowed [{allowed_str}]"
            if grad_ok
            else f"JD strictly requires {allowed_str} pass-outs; your batch is {candidate.graduation_year}."
        )
        hard_checks.append(HardFilterCheck(rule="Passed-Out Batch", passed=grad_ok, detail=detail))
        if not grad_ok:
            reasons.append(detail)

    # 2. Years of Experience Check
    yoe_min_ok = candidate.years_of_experience >= job.min_yoe
    yoe_max_ok = job.max_yoe is None or candidate.years_of_experience <= job.max_yoe
    yoe_ok = yoe_min_ok and yoe_max_ok
    if not yoe_min_ok:
        detail = f"Requires at least {job.min_yoe} yrs experience; profile shows {candidate.years_of_experience} yrs."
        reasons.append(detail)
    elif not yoe_max_ok:
        detail = f"Role caps experience at {job.max_yoe} yrs (you have {candidate.years_of_experience} yrs — overqualified filter risk)."
        reasons.append(detail)
    else:
        detail = f"Experience {candidate.years_of_experience} yrs fits requirement ({job.min_yoe}+ yrs)."
    hard_checks.append(HardFilterCheck(rule="Experience Band", passed=yoe_ok, detail=detail))

    # 3. Degree / Qualification Check
    if job.required_degrees:
        cand_deg = candidate.degree.lower()
        deg_ok = any(req.lower() in cand_deg for req in job.required_degrees)
        detail = (
            f"Degree '{candidate.degree}' satisfies {job.required_degrees}."
            if deg_ok
            else f"Degree '{candidate.degree}' does not match required {job.required_degrees}."
        )
        hard_checks.append(HardFilterCheck(rule="Degree Gate", passed=deg_ok, detail=detail))
        if not deg_ok:
            reasons.append(detail)

    # 4. CGPA Cutoff Check
    if job.min_cgpa is not None:
        if candidate.cgpa is None:
            cgpa_ok = False
            detail = f"JD specifies minimum {job.min_cgpa} CGPA, but profile CGPA is not provided."
        else:
            cgpa_ok = candidate.cgpa >= job.min_cgpa
            detail = (
                f"CGPA {candidate.cgpa} meets {job.min_cgpa} cutoff."
                if cgpa_ok
                else f"CGPA {candidate.cgpa} is below the {job.min_cgpa} cutoff."
            )
        hard_checks.append(HardFilterCheck(rule="CGPA Cutoff", passed=cgpa_ok, detail=detail))
        if not cgpa_ok:
            reasons.append(detail)

    hard_passed = all(c.passed for c in hard_checks)

    # Layer 2: Skill & Context Matching
    cand_skills = _normalize(candidate.skills)
    resume_lower = candidate.resume_text.lower()
    req_skills = _normalize(job.required_skills)
    pref_skills = _normalize(job.preferred_skills)

    matched: list[str] = []
    missing_req: list[str] = []
    missing_pref: list[str] = []

    for key, label in req_skills.items():
        if key in cand_skills or (resume_lower and _text_contains_skill(resume_lower, key)):
            matched.append(label)
        else:
            missing_req.append(label)

    for key, label in pref_skills.items():
        if key in cand_skills or (resume_lower and _text_contains_skill(resume_lower, key)):
            matched.append(label)
        else:
            missing_pref.append(label)

    req_score = (
        (len(req_skills) - len(missing_req)) / len(req_skills) * 75.0
        if req_skills
        else 75.0
    )
    pref_score = (
        (len(pref_skills) - len(missing_pref)) / len(pref_skills) * 25.0
        if pref_skills
        else 25.0
    )
    match_pct = round(min(100.0, req_score + pref_score), 1)

    if missing_req:
        reasons.append(f"Missing mandatory skills: {', '.join(missing_req)}.")
        actions.append(
            f"Build or highlight verifiable proof of {', '.join(missing_req[:3])} before applying."
        )
    if missing_pref:
        actions.append(f"Good-to-have skills missing: {', '.join(missing_pref[:3])}.")

    # Truth Verdict & Honest Shortlist Probability
    if not hard_passed:
        verdict = TruthVerdict.INELIGIBLE
        shortlist_prob = round(min(12.0, match_pct * 0.12), 1)
        actions.insert(
            0,
            "Skip cold applying here — ATS hard filters will likely auto-reject. Target matching batch/YoE roles or ask a recruiter for an exception.",
        )
    elif match_pct >= 75.0 and not missing_req:
        verdict = TruthVerdict.STRONG_MATCH
        shortlist_prob = round(min(92.0, 45.0 + match_pct * 0.45), 1)
        reasons.append("All hard eligibility gates passed with strong required-skill coverage.")
        actions.insert(0, "Apply directly on the company portal and ask 1–2 alumni/engineers for a referral.")
    elif match_pct >= 50.0 and len(missing_req) <= 1:
        verdict = TruthVerdict.STRETCH
        shortlist_prob = round(25.0 + match_pct * 0.35, 1)
        reasons.append("Meets core eligibility, but cold-apply odds are medium due to partial skill gaps.")
        actions.insert(0, "Do not rely on cold apply — prioritize an internal referral to clear resume screening.")
    else:
        verdict = TruthVerdict.LOW_CHANCE
        shortlist_prob = round(max(8.0, match_pct * 0.3), 1)
        reasons.append("Passes eligibility rules, but heavy mandatory-skill mismatch lowers shortlist odds.")

    return FitCheckResponse(
        verdict=verdict,
        match_percentage=match_pct,
        shortlist_probability=shortlist_prob,
        hard_filters_passed=hard_passed,
        hard_filter_checks=hard_checks,
        matched_skills=matched,
        missing_required_skills=missing_req,
        missing_preferred_skills=missing_pref,
        truthful_reasons=reasons,
        action_items=actions,
    )
