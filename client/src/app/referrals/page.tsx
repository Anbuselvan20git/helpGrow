"use client";

import { useCallback, useEffect, useState } from "react";
import { UserPlus } from "lucide-react";

import { apiFetch } from "@/lib/api";
import type {
  ConnectionItem,
  ReferralAnalytics,
  ReferralOutreachItem,
} from "@/types";

export default function ReferralsPage() {
  const [connections, setConnections] = useState<ConnectionItem[]>([]);
  const [outreach, setOutreach] = useState<ReferralOutreachItem[]>([]);
  const [analytics, setAnalytics] = useState<ReferralAnalytics | null>(null);

  const [fullName, setFullName] = useState("");
  const [companyName, setCompanyName] = useState("");
  const [roleTitle, setRoleTitle] = useState("");
  const [relationshipType, setRelationshipType] = useState("College Alumni");

  const loadData = useCallback(async () => {
    const [conns, out, stats] = await Promise.all([
      apiFetch<ConnectionItem[]>("/referrals/connections"),
      apiFetch<ReferralOutreachItem[]>("/referrals/outreach"),
      apiFetch<ReferralAnalytics>("/referrals/analytics"),
    ]);
    setConnections(conns);
    setOutreach(out);
    setAnalytics(stats);
  }, []);

  useEffect(() => {
    loadData().catch(() => {});
  }, [loadData]);

  async function addConnection(e: React.FormEvent) {
    e.preventDefault();
    if (!fullName.trim() || !companyName.trim()) return;
    await apiFetch<ConnectionItem>("/referrals/connections", {
      method: "POST",
      body: JSON.stringify({
        full_name: fullName.trim(),
        company_name: companyName.trim(),
        role_title: roleTitle.trim(),
        relationship_type: relationshipType,
      }),
    });
    setFullName("");
    setCompanyName("");
    setRoleTitle("");
    await loadData();
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">
          LinkedIn Connections & Referral CRM
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Manage contacts by company, track referral asks, and measure reply & referral rates.
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-4">
        <Metric label="Total Outreach" value={analytics ? String(analytics.total_outreach) : "—"} />
        <Metric label="Replied" value={analytics ? String(analytics.total_replied) : "—"} />
        <Metric label="Reply Rate" value={analytics ? `${analytics.reply_rate_pct}%` : "—"} />
        <Metric label="Referral Rate" value={analytics ? `${analytics.referral_rate_pct}%` : "—"} />
      </div>

      <form
        onSubmit={addConnection}
        className="grid gap-3 rounded-xl border border-slate-800 bg-slate-900/60 p-4 md:grid-cols-5"
      >
        <input
          placeholder="Contact Name"
          value={fullName}
          onChange={(e) => setFullName(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
        />
        <input
          placeholder="Company"
          value={companyName}
          onChange={(e) => setCompanyName(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
        />
        <input
          placeholder="Their Role"
          value={roleTitle}
          onChange={(e) => setRoleTitle(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
        />
        <select
          value={relationshipType}
          onChange={(e) => setRelationshipType(e.target.value)}
          className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
        >
          <option>College Alumni</option>
          <option>Ex-Colleague</option>
          <option>2nd-Degree</option>
          <option>Recruiter</option>
        </select>
        <button
          type="submit"
          className="inline-flex items-center justify-center gap-2 rounded-lg bg-emerald-500 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-emerald-400"
        >
          <UserPlus className="h-4 w-4" /> Add Contact
        </button>
      </form>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
          <h2 className="font-semibold mb-3">Saved Connections ({connections.length})</h2>
          <div className="space-y-2.5">
            {connections.map((c) => (
              <div
                key={c.id}
                className="flex items-center justify-between rounded-lg border border-slate-800 bg-slate-950/60 p-3 text-sm"
              >
                <div>
                  <div className="font-medium">{c.full_name}</div>
                  <div className="text-xs text-slate-400">
                    {c.role_title || "Employee"} @ {c.company_name}
                  </div>
                </div>
                <span className="rounded-full bg-slate-800 px-2.5 py-1 text-xs text-sky-300">
                  {c.relationship_type}
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
          <h2 className="font-semibold mb-3">Referral Outreach Log ({outreach.length})</h2>
          <div className="space-y-2.5">
            {outreach.map((o) => (
              <div
                key={o.id}
                className="flex items-center justify-between rounded-lg border border-slate-800 bg-slate-950/60 p-3 text-sm"
              >
                <div>
                  <div className="font-medium">{o.target_role}</div>
                  <div className="text-xs text-slate-400">
                    Replied: {o.replied ? "Yes" : "Pending"} · Referred:{" "}
                    {o.referred ? "Yes" : "No"}
                  </div>
                </div>
                <span className="rounded-full bg-emerald-500/15 px-2.5 py-1 text-xs text-emerald-300">
                  {o.status}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
      <div className="text-xs text-slate-400">{label}</div>
      <div className="text-2xl font-bold mt-1">{value}</div>
    </div>
  );
}
