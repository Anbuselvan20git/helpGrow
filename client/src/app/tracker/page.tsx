"use client";

import { useCallback, useEffect, useState } from "react";
import { Plus } from "lucide-react";

import { apiFetch } from "@/lib/api";
import type { ApplicationItem } from "@/types";

const STAGES = [
  "Saved",
  "Referral Requested",
  "Applied",
  "OA / Screening",
  "Interview",
  "Offer",
  "Rejected",
  "Ghosted",
];

export default function TrackerPage() {
  const [items, setItems] = useState<ApplicationItem[]>([]);
  const [portalFilter, setPortalFilter] = useState("");
  const [stageFilter, setStageFilter] = useState("");
  const [companyFilter, setCompanyFilter] = useState("");

  const [companyName, setCompanyName] = useState("");
  const [roleTitle, setRoleTitle] = useState("");
  const [portal, setPortal] = useState("LinkedIn");
  const [channel, setChannel] = useState("Cold Apply");

  const loadApplications = useCallback(async () => {
    const params = new URLSearchParams();
    if (portalFilter) params.set("portal", portalFilter);
    if (stageFilter) params.set("stage", stageFilter);
    if (companyFilter) params.set("company", companyFilter);
    const query = params.toString() ? `?${params.toString()}` : "";
    const data = await apiFetch<ApplicationItem[]>(`/applications${query}`);
    setItems(data);
  }, [portalFilter, stageFilter, companyFilter]);

  useEffect(() => {
    loadApplications().catch(() => {});
  }, [loadApplications]);

  async function handleCreate(e: React.FormEvent) {
    e.preventDefault();
    if (!companyName.trim() || !roleTitle.trim()) return;
    await apiFetch<ApplicationItem>("/applications", {
      method: "POST",
      body: JSON.stringify({
        company_name: companyName.trim(),
        role_title: roleTitle.trim(),
        portal,
        channel,
        stage: "Applied",
      }),
    });
    setCompanyName("");
    setRoleTitle("");
    await loadApplications();
  }

  async function handleStageChange(id: string, stage: string) {
    await apiFetch<ApplicationItem>(`/applications/${id}`, {
      method: "PATCH",
      body: JSON.stringify({ stage }),
    });
    await loadApplications();
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">Application Tracker</h1>
        <p className="text-sm text-slate-400 mt-1">
          Track applications across job portals, channels, resume versions, and truth verdicts.
        </p>
      </div>

      <form
        onSubmit={handleCreate}
        className="grid gap-3 rounded-xl border border-slate-800 bg-slate-900/60 p-4 md:grid-cols-5"
      >
        <input
          placeholder="Company (e.g. Swiggy)"
          value={companyName}
          onChange={(e) => setCompanyName(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm outline-none focus:border-emerald-500"
        />
        <input
          placeholder="Role Title (e.g. SDE-1)"
          value={roleTitle}
          onChange={(e) => setRoleTitle(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm outline-none focus:border-emerald-500"
        />
        <select
          value={portal}
          onChange={(e) => setPortal(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
        >
          <option>LinkedIn</option>
          <option>Naukri</option>
          <option>Company Career Portal</option>
          <option>Wellfound</option>
          <option>Instahyre</option>
        </select>
        <select
          value={channel}
          onChange={(e) => setChannel(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
        >
          <option>Cold Apply</option>
          <option>Referral</option>
          <option>Recruiter Inbound</option>
        </select>
        <button
          type="submit"
          className="inline-flex items-center justify-center gap-2 rounded-lg bg-emerald-500 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-emerald-400"
        >
          <Plus className="h-4 w-4" /> Add Application
        </button>
      </form>

      <div className="flex flex-wrap gap-3">
        <input
          placeholder="Filter by company..."
          value={companyFilter}
          onChange={(e) => setCompanyFilter(e.target.value)}
          className="rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-sm"
        />
        <input
          placeholder="Filter by portal..."
          value={portalFilter}
          onChange={(e) => setPortalFilter(e.target.value)}
          className="rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-sm"
        />
        <select
          value={stageFilter}
          onChange={(e) => setStageFilter(e.target.value)}
          className="rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-sm"
        >
          <option value="">All Stages</option>
          {STAGES.map((s) => (
            <option key={s} value={s}>
              {s}
            </option>
          ))}
        </select>
      </div>

      <div className="overflow-x-auto rounded-xl border border-slate-800 bg-slate-900/60">
        <table className="w-full text-left text-sm">
          <thead className="border-b border-slate-800 text-xs uppercase text-slate-400">
            <tr>
              <th className="px-4 py-3">Company & Role</th>
              <th className="px-4 py-3">Portal</th>
              <th className="px-4 py-3">Channel</th>
              <th className="px-4 py-3">Truth Fit</th>
              <th className="px-4 py-3">Stage</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/80">
            {items.map((item) => (
              <tr key={item.id} className="hover:bg-slate-800/30">
                <td className="px-4 py-3">
                  <div className="font-medium text-slate-100">{item.company_name}</div>
                  <div className="text-xs text-slate-400">{item.role_title}</div>
                </td>
                <td className="px-4 py-3 text-slate-300">{item.portal}</td>
                <td className="px-4 py-3 text-slate-300">{item.channel}</td>
                <td className="px-4 py-3">
                  {item.truth_match_score !== null ? (
                    <span className="rounded-full bg-slate-800 px-2.5 py-1 text-xs font-medium text-emerald-300">
                      {item.truth_match_score}% · {item.truth_verdict}
                    </span>
                  ) : (
                    <span className="text-xs text-slate-500">Not checked</span>
                  )}
                </td>
                <td className="px-4 py-3">
                  <select
                    value={item.stage}
                    onChange={(e) => handleStageChange(item.id, e.target.value)}
                    className="rounded-md border border-slate-700 bg-slate-950 px-2.5 py-1 text-xs"
                  >
                    {STAGES.map((s) => (
                      <option key={s} value={s}>
                        {s}
                      </option>
                    ))}
                  </select>
                </td>
              </tr>
            ))}
            {items.length === 0 && (
              <tr>
                <td colSpan={5} className="px-4 py-8 text-center text-slate-500">
                  No applications match your filters.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
