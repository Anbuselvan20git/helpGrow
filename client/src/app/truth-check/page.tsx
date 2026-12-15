"use client";

import { useState } from "react";
import { AlertTriangle, CheckCircle2, ShieldAlert } from "lucide-react";

import { apiFetch } from "@/lib/api";
import type { FitCheckResponse } from "@/types";

export default function TruthCheckPage() {
  const [gradYear, setGradYear] = useState(2024);
  const [yoe, setYoe] = useState(1.0);
  const [degree, setDegree] = useState("B.Tech Computer Science");
  const [cgpa, setCgpa] = useState(8.1);
  const [candSkills, setCandSkills] = useState("Python, React, PostgreSQL, Git");

  const [jobTitle, setJobTitle] = useState("Backend Engineer I");
  const [companyName, setCompanyName] = useState("Razorpay");
  const [allowedGradYears, setAllowedGradYears] = useState("2025, 2026");
  const [minYoe, setMinYoe] = useState(0);
  const [requiredDegrees, setRequiredDegrees] = useState("B.Tech, B.E");
  const [minCgpa, setMinCgpa] = useState(7.5);
  const [reqSkills, setReqSkills] = useState("Python, FastAPI, PostgreSQL, Docker");
  const [prefSkills, setPrefSkills] = useState("Redis, Kubernetes");

  const [result, setResult] = useState<FitCheckResponse | null>(null);
  const [loading, setLoading] = useState(false);

  async function runTruthCheck(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    try {
      const parseList = (raw: string) =>
        raw
          .split(",")
          .map((s) => s.trim())
          .filter(Boolean);

      const payload = {
        candidate: {
          graduation_year: Number(gradYear),
          years_of_experience: Number(yoe),
          degree,
          cgpa: Number(cgpa),
          skills: parseList(candSkills),
          location: "India",
        },
        job: {
          title: jobTitle,
          company_name: companyName,
          allowed_grad_years: parseList(allowedGradYears).map(Number).filter((n) => !Number.isNaN(n)),
          min_yoe: Number(minYoe),
          required_degrees: parseList(requiredDegrees),
          min_cgpa: Number(minCgpa),
          required_skills: parseList(reqSkills),
          preferred_skills: parseList(prefSkills),
        },
      };

      const res = await apiFetch<FitCheckResponse>("/truth/check", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      setResult(res);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">
          Brutal-Honesty Resume vs. JD Fit Engine
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Checks non-negotiable batch, YoE, degree, CGPA, and skill gates before you waste an application.
        </p>
      </div>

      <form onSubmit={runTruthCheck} className="grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5 space-y-3">
          <h2 className="font-semibold text-emerald-300">Candidate Profile</h2>
          <div className="grid grid-cols-2 gap-3">
            <Field label="Passed-Out Year">
              <input
                type="number"
                value={gradYear}
                onChange={(e) => setGradYear(Number(e.target.value))}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
            <Field label="Experience (Years)">
              <input
                type="number"
                step="0.5"
                value={yoe}
                onChange={(e) => setYoe(Number(e.target.value))}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
          </div>
          <div className="grid grid-cols-2 gap-3">
            <Field label="Degree">
              <input
                value={degree}
                onChange={(e) => setDegree(e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
            <Field label="CGPA">
              <input
                type="number"
                step="0.1"
                value={cgpa}
                onChange={(e) => setCgpa(Number(e.target.value))}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
          </div>
          <Field label="Resume Skills (comma-separated)">
            <textarea
              rows={2}
              value={candSkills}
              onChange={(e) => setCandSkills(e.target.value)}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
            />
          </Field>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5 space-y-3">
          <h2 className="font-semibold text-sky-300">Job Requirements</h2>
          <div className="grid grid-cols-2 gap-3">
            <Field label="Company">
              <input
                value={companyName}
                onChange={(e) => setCompanyName(e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
            <Field label="Role Title">
              <input
                value={jobTitle}
                onChange={(e) => setJobTitle(e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
          </div>
          <div className="grid grid-cols-3 gap-3">
            <Field label="Allowed Batches">
              <input
                value={allowedGradYears}
                onChange={(e) => setAllowedGradYears(e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
            <Field label="Min YoE">
              <input
                type="number"
                step="0.5"
                value={minYoe}
                onChange={(e) => setMinYoe(Number(e.target.value))}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
            <Field label="Min CGPA">
              <input
                type="number"
                step="0.1"
                value={minCgpa}
                onChange={(e) => setMinCgpa(Number(e.target.value))}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
              />
            </Field>
          </div>
          <Field label="Required Degrees">
            <input
              value={requiredDegrees}
              onChange={(e) => setRequiredDegrees(e.target.value)}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
            />
          </Field>
          <Field label="Mandatory Skills">
            <input
              value={reqSkills}
              onChange={(e) => setReqSkills(e.target.value)}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
            />
          </Field>
          <Field label="Preferred Skills">
            <input
              value={prefSkills}
              onChange={(e) => setPrefSkills(e.target.value)}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
            />
          </Field>
        </div>

        <div className="lg:col-span-2">
          <button
            type="submit"
            disabled={loading}
            className="rounded-lg bg-emerald-500 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-emerald-400 disabled:opacity-50"
          >
            {loading ? "Evaluating..." : "Run Honest Eligibility & Fit Check"}
          </button>
        </div>
      </form>

      {result && (
        <div className="rounded-xl border border-slate-800 bg-slate-900/80 p-6 space-y-5">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="flex items-center gap-3">
              {result.hard_filters_passed ? (
                <CheckCircle2 className="h-7 w-7 text-emerald-400" />
              ) : (
                <ShieldAlert className="h-7 w-7 text-rose-400" />
              )}
              <div>
                <div className="text-lg font-bold">{result.verdict}</div>
                <div className="text-xs text-slate-400">
                  Skill Match: {result.match_percentage}% · Estimated Shortlist Odds:{" "}
                  {result.shortlist_probability}%
                </div>
              </div>
            </div>
          </div>

          <div className="grid gap-3 md:grid-cols-2">
            {result.hard_filter_checks.map((c) => (
              <div
                key={c.rule}
                className="flex items-start gap-2.5 rounded-lg border border-slate-800 bg-slate-950/70 p-3 text-xs"
              >
                {c.passed ? (
                  <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />
                ) : (
                  <AlertTriangle className="h-4 w-4 text-rose-400 shrink-0 mt-0.5" />
                )}
                <div>
                  <div className="font-semibold text-slate-200">{c.rule}</div>
                  <div className="text-slate-400 mt-0.5">{c.detail}</div>
                </div>
              </div>
            ))}
          </div>

          <div className="grid gap-4 md:grid-cols-2 text-sm">
            <div>
              <h3 className="font-semibold text-rose-300 mb-2">Truthful Reasons</h3>
              <ul className="list-disc pl-5 space-y-1 text-slate-300">
                {result.truthful_reasons.map((r, idx) => (
                  <li key={idx}>{r}</li>
                ))}
              </ul>
            </div>
            <div>
              <h3 className="font-semibold text-emerald-300 mb-2">Recommended Actions</h3>
              <ul className="list-disc pl-5 space-y-1 text-slate-300">
                {result.action_items.map((a, idx) => (
                  <li key={idx}>{a}</li>
                ))}
              </ul>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <label className="block space-y-1">
      <span className="text-xs text-slate-400">{label}</span>
      {children}
    </label>
  );
}
