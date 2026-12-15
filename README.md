<div align="center">

# helpGrow

**An honest, open-source job search workspace built for job seekers — not recruiters or advertisers.**

*Check your real eligibility before applying. Track every portal and referral. Research companies with clarity.*

</div>

---

## Why helpGrow?

Searching for a job today is noisy and exhausting:
- Job boards push **promoted listings** over roles you actually qualify for.
- Candidates waste hours applying to jobs where **hidden filters** (graduation year, experience cutoff, degree) cause instant auto-rejection.
- Applications, LinkedIn referral DMs, and interview prep notes end up scattered across spreadsheets and browser tabs.

**helpGrow** brings everything into one honest workspace that respects a job seeker's time.

---

## Core Services

| Service | What It Solves |
| :--- | :--- |
| **Application Tracker** | Track every application across LinkedIn, Naukri, company career pages, and referrals in one place with multi-dimensional filters and stage conversion rates. |
| **Truth & JD Fit Engine** | Compares your resume and profile against a job description and gives an honest verdict (**Apply**, **Use Referral**, or **Ineligible**) with exact disqualifying reasons before you apply. |
| **Referral CRM** | Organize LinkedIn connections by company, track referral requests and follow-ups, and measure your reply and referral conversion rates. |
| **Curated & Peer Jobs** | A zero-promotion job feed filtered strictly by your batch and experience, enriched with anonymized jobs peers have applied to across portals. |
| **Company & Interview Hub** | Understand how a company makes money, its tech stack, workforce breakdown, fresher opportunities, real salary ranges, and round-by-round interview experiences shared by placed candidates. |

---

## Quick Start

### Prerequisites
- **Node.js** (v20+)
- **Python** (3.11+)

### 1. Start the Backend Service

```powershell
cd server
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

> Runs locally out of the box using an embedded database with sample starter data.

### 2. Start the Web App

```powershell
cd client
npm.cmd run dev
```

Open **[http://localhost:3000](http://localhost:3000)** in your browser.

---

## Roadmap

- [x] Core Application Tracker & Funnel Analytics
- [x] Brutal-Honesty Eligibility & Resume Match Engine
- [x] LinkedIn Connection & Referral Tracker
- [x] Curated & Crowdsourced Job Feed
- [x] Company Dossiers, Selection Rounds & Salary Clarity
- [ ] LinkedIn Connections CSV Importer
- [ ] 1-Click Browser Extension for Portal Capture
- [ ] Automated Career Page Sync (Greenhouse, Lever, Ashby)

---

## Contributing

Contributions are welcome from students, job seekers, and engineers!

1. Fork the repository and create a feature branch (`git checkout -b feat/your-idea`).
2. Make your changes and verify tests pass.
3. Open a Pull Request describing **what problem it solves for job seekers**.

---

## License

Released under the **MIT License**.
