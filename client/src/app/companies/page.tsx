"use client";

import { useEffect, useState } from "react";

import { apiFetch } from "@/lib/api";
import type { CompanyDossierItem } from "@/types";

export default function CompaniesPage() {
  const [companies, setCompanies] = useState<CompanyDossierItem[]>([]);

  useEffect(() => {
    apiFetch<CompanyDossierItem[]>("/companies")
      .then(setCompanies)
      .catch(() => {});
  }, []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">
          Company Intelligence, Rounds & Salaries
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Understand how companies make revenue, their tech stack, workforce breakdown, selection rounds, and real compensation.
        </p>
      </div>

      <div className="space-y-6">
        {companies.map((c) => (
          <div
            key={c.id}
            className="rounded-xl border border-slate-800 bg-slate-900/60 p-6 space-y-5"
          >
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div>
                <h2 className="text-xl font-bold">{c.name}</h2>
                <p className="text-sm text-slate-300 mt-1">{c.business_model}</p>
                <p className="text-xs text-slate-400 mt-1">{c.revenue_summary}</p>
              </div>
              <div className="flex gap-3 text-xs">
                <div className="rounded-lg border border-slate-800 bg-slate-950 px-3 py-2">
                  <div className="text-slate-400">Headcount</div>
                  <div className="font-semibold text-sm mt-0.5">
                    {c.employee_count ?? "—"}
                  </div>
                </div>
                <div className="rounded-lg border border-slate-800 bg-slate-950 px-3 py-2">
                  <div className="text-slate-400">Fresher Score</div>
                  <div className="font-semibold text-sm text-emerald-400 mt-0.5">
                    {c.fresher_friendly_score ?? "—"} / 100
                  </div>
                </div>
              </div>
            </div>

            <div className="flex flex-wrap gap-1.5">
              {c.tech_stack.map((tech) => (
                <span
                  key={tech}
                  className="rounded-md border border-slate-700 bg-slate-950 px-2.5 py-1 text-xs text-sky-300"
                >
                  {tech}
                </span>
              ))}
            </div>

            {c.workforce_breakdown.experience_distribution && (
              <div className="grid gap-4 md:grid-cols-2 rounded-lg border border-slate-800 bg-slate-950/60 p-4 text-xs">
                <div>
                  <div className="font-semibold text-slate-200 mb-2">
                    Workforce Experience Distribution
                  </div>
                  <div className="flex flex-wrap gap-3 text-slate-300">
                    {Object.entries(c.workforce_breakdown.experience_distribution).map(
                      ([band, pct]) => (
                        <span key={band}>
                          {band}: <strong>{pct}%</strong>
                        </span>
                      )
                    )}
                  </div>
                </div>
                {c.workforce_breakdown.gender_ratio && (
                  <div>
                    <div className="font-semibold text-slate-200 mb-2">
                      Gender Ratio
                    </div>
                    <div className="flex gap-4 text-slate-300">
                      {Object.entries(c.workforce_breakdown.gender_ratio).map(
                        ([k, pct]) => (
                          <span key={k} className="capitalize">
                            {k}: <strong>{pct}%</strong>
                          </span>
                        )
                      )}
                    </div>
                  </div>
                )}
              </div>
            )}

            <div className="grid gap-4 lg:grid-cols-2">
              <div className="space-y-2">
                <h3 className="text-sm font-semibold text-emerald-300">
                  Selection Rounds & Student Experiences
                </h3>
                {c.interview_experiences.length === 0 ? (
                  <p className="text-xs text-slate-500">No interview reports yet.</p>
                ) : (
                  c.interview_experiences.map((exp) => (
                    <div
                      key={exp.id}
                      className="rounded-lg border border-slate-800 bg-slate-950/70 p-3 text-xs space-y-2"
                    >
                      <div className="flex justify-between font-semibold text-slate-200">
                        <span>
                          {exp.role_title} ({exp.hiring_track} · {exp.batch_year})
                        </span>
                        <span className="text-emerald-400">{exp.verdict}</span>
                      </div>
                      <ul className="space-y-1 text-slate-300">
                        {exp.rounds.map((r, i) => (
                          <li key={i}>
                            <span className="font-medium text-slate-200">{r.round}:</span>{" "}
                            {r.focus}
                          </li>
                        ))}
                      </ul>
                      <p className="text-slate-400 italic">{exp.takeaways}</p>
                    </div>
                  ))
                )}
              </div>

              <div className="space-y-2">
                <h3 className="text-sm font-semibold text-sky-300">
                  Expected Salaries & Role Reality
                </h3>
                {c.salary_reports.map((sal) => {
                  const total = sal.base_annual + sal.bonus_annual + sal.equity_annual;
                  return (
                    <div
                      key={sal.id}
                      className="rounded-lg border border-slate-800 bg-slate-950/70 p-3 text-xs space-y-1.5"
                    >
                      <div className="flex justify-between font-semibold text-slate-200">
                        <span>
                          {sal.role_title} · {sal.experience_band}
                        </span>
                        <span className="text-sky-300">
                          {sal.currency} {(total / 100000).toFixed(1)}L Total
                        </span>
                      </div>
                      <div className="text-slate-400">
                        Base {(sal.base_annual / 100000).toFixed(1)}L + Bonus{" "}
                        {(sal.bonus_annual / 100000).toFixed(1)}L + Equity{" "}
                        {(sal.equity_annual / 100000).toFixed(1)}L · {sal.location}
                      </div>
                      <p className="text-slate-300">{sal.role_reality_summary}</p>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
