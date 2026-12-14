from enum import StrEnum


class ApplicationStage(StrEnum):
    SAVED = "Saved"
    REFERRAL_REQUESTED = "Referral Requested"
    APPLIED = "Applied"
    OA_SCREENING = "OA / Screening"
    INTERVIEW = "Interview"
    OFFER = "Offer"
    REJECTED = "Rejected"
    GHOSTED = "Ghosted"


class TruthVerdict(StrEnum):
    STRONG_MATCH = "Strong Match (Apply)"
    STRETCH = "Borderline / Stretch (Use Referral)"
    LOW_CHANCE = "Low Probability (Likely Filtered)"
    INELIGIBLE = "Ineligible (Hard Reject Risk)"
