"use client";

import { useCallback, useEffect, useState } from "react";
import { ExternalLink, Users } from "lucide-react";

import { apiFetch } from "@/lib/api";
import type { JobPostingItem } from "@/types";

export default function JobsPage() {
  const [jobs, setJobs] = useState<JobPostingItem[]>([]);
  const [gradYear, setGradYear] = useState("");
  const [maxYoe, setMaxYoe] = useState("");

  const loadJobs = useCallback(async () => {
    const params = new URLSearchParams();
    if (gradYear) params.set("grad_year", gradYear);
    if (maxYoe) params.set("max_yoe", maxYoe);
    const query = params.toString() ? `?${params.toString()}` : "";
    const data = await apiFetch<JobPostingItem[]>(`/jobs${query}`);
    setJobs(data);
  }, [gradYear, maxYoe]);

  useEffect(() => {
    loadJobs().catch(() => {});
  }, [loadJobs]);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">
          Curated & Crowdsourced Job Feed
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Zero promoted listings. Validated by batch/YoE eligibility and enriched by peer applications across portals.
        </p>
      </div>

      <div className="flex flex-wrap gap-3">
        <input
          type="number"
          placeholder="Your batch (e.g. 2025)"
          value={gradYear}
          onChange={(e) => setGradYear(e.target.value)}
          className="rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-sm w-48"
        />
        <input
          type="number"
          step="0.5"
          placeholder="Your max YoE (e.g. 1)"
          value={maxYoe}
          onChange={(e) => setMaxYoe(e.target.value)}
          className="rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-sm w-48"
        />
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        {jobs.map((job) => (
          <div
            key={job.id}
            className="rounded-xl border border-slate-800 bg-slate-900/60 p-5 space-y-3"
          >
            <div className="flex items-start justify-between gap-2">
              <div>
                <div className="text-xs font-medium text-emerald-400">
                  {job.company_name} · {job.source_portal}
                </div>
                <h2 className="text-base font-semibold mt-0.5">{job.title}</h2>
                <div className="text-xs text-slate-400 mt-0.5">
                  {job.location} · {job.min_yoe}–{job.max_yoe ?? "Any"} YoE · Batches:{" "}
                  {job.allowed_grad_years.length ? job.allowed_grad_years.join(", ") : "Open"}
                </div>
              </div>
              {job.apply_url && (
                <a
                  href={job.apply_url}
                  target="_blank"
                  rel="noreferrer"
                  className="rounded-lg border border-slate-700 p-2 text-slate-300 hover:text-white"
                >
                  <ExternalLink className="h-4 w-4" />
                </a>
              )}
            </div>

            <div className="flex flex-wrap gap-1.5">
              {job.required_skills.map((skill) => (
                <span
                  key={skill}
                  className="rounded-md bg-slate-800 px-2 py-0.5 text-xs text-slate-200"
                >
                  {skill}
                </span>
              ))}
            </div>

            <div className="flex items-center justify-between pt-2 border-t border-slate-800 text-xs text-slate-400">
              <span className="inline-flex items-center gap-1.5">
                <Users className="h-3.5 w-3.5 text-sky-400" />
                {job.peer_apply_count} peers applied
              </span>
              <span>Ghost Risk: {job.ghost_risk_score}%</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
