"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { ArrowRight, Briefcase, ShieldCheck, TrendingUp, Users } from "lucide-react";

import { apiFetch } from "@/lib/api";
import type { ReferralAnalytics, TrackerAnalytics } from "@/types";

export default function OverviewPage() {
  const [trackerStats, setTrackerStats] = useState<TrackerAnalytics | null>(null);
  const [referralStats, setReferralStats] = useState<ReferralAnalytics | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([
      apiFetch<TrackerAnalytics>("/applications/analytics"),
      apiFetch<ReferralAnalytics>("/referrals/analytics"),
    ])
      .then(([t, r]) => {
        setTrackerStats(t);
        setReferralStats(r);
      })
      .catch((err: Error) => setError(err.message));
  }, []);

  const stageChartData = trackerStats
    ? Object.entries(trackerStats.by_stage).map(([name, count]) => ({
        name,
        count,
      }))
    : [];

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">
            Job Search Command Center
          </h1>
          <p className="text-sm text-slate-400 mt-1">
            Track multi-portal applications, referral ROI, and truthful eligibility across every role.
          </p>
        </div>
        <Link
          href="/truth-check"
          className="inline-flex items-center gap-2 rounded-lg bg-emerald-500 px-4 py-2.5 text-sm font-semibold text-slate-950 hover:bg-emerald-400 transition-colors"
        >
          <ShieldCheck className="h-4 w-4" />
          Check Resume vs JD
        </Link>
      </div>

      {error && (
        <div className="rounded-lg border border-amber-500/40 bg-amber-500/10 p-4 text-sm text-amber-200">
          Backend API not reachable ({error}). Start FastAPI on port 8000 to view live data.
        </div>
      )}

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard
          label="Tracked Applications"
          value={trackerStats ? String(trackerStats.total_applications) : "—"}
          sub="Across all portals"
          icon={<Briefcase className="h-4 w-4 text-emerald-400" />}
        />
        <StatCard
          label="Referral Callback Rate"
          value={trackerStats ? `${trackerStats.referral_conversion_rate}%` : "—"}
          sub={`vs ${trackerStats?.cold_conversion_rate ?? 0}% cold apply`}
          icon={<TrendingUp className="h-4 w-4 text-sky-400" />}
        />
        <StatCard
          label="Referral Reply Rate"
          value={referralStats ? `${referralStats.reply_rate_pct}%` : "—"}
          sub={`${referralStats?.total_referred ?? 0} referrals secured`}
          icon={<Users className="h-4 w-4 text-violet-400" />}
        />
        <StatCard
          label="Active Portals"
          value={trackerStats ? String(Object.keys(trackerStats.by_portal).length) : "—"}
          sub="LinkedIn, Naukri, Career Pages"
          icon={<ShieldCheck className="h-4 w-4 text-amber-400" />}
        />
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2 rounded-xl border border-slate-800 bg-slate-900/60 p-5">
          <h2 className="text-base font-semibold mb-4">Application Stage Funnel</h2>
          <div className="h-64 w-full">
            {stageChartData.length > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={stageChartData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                  <XAxis dataKey="name" stroke="#94a3b8" fontSize={12} />
                  <YAxis stroke="#94a3b8" fontSize={12} allowDecimals={false} />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: "#0f172a",
                      borderColor: "#334155",
                      borderRadius: "8px",
                    }}
                  />
                  <Bar dataKey="count" fill="#10b981" radius={[6, 6, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-full flex items-center justify-center text-sm text-slate-500">
                No stage data loaded yet.
              </div>
            )}
          </div>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5 space-y-3">
          <h2 className="text-base font-semibold">Core Workflows</h2>
          <QuickLink
            href="/tracker"
            title="Multi-Portal Application Tracker"
            desc="Filter by portal, company, role, and stage."
          />
          <QuickLink
            href="/referrals"
            title="LinkedIn Referral CRM"
            desc="Track asks, replies, and referral conversion."
          />
          <QuickLink
            href="/jobs"
            title="Validated & Crowdsourced Jobs"
            desc="Zero promoted spam; peer-verified openings."
          />
          <QuickLink
            href="/companies"
            title="Company Rounds & Salaries"
            desc="Interview rounds, tech stack, revenue, and workforce stats."
          />
        </div>
      </div>
    </div>
  );
}

function StatCard({
  label,
  value,
  sub,
  icon,
}: {
  label: string;
  value: string;
  sub: string;
  icon: React.ReactNode;
}) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
      <div className="flex items-center justify-between text-xs text-slate-400">
        <span>{label}</span>
        {icon}
      </div>
      <div className="mt-2 text-2xl font-bold">{value}</div>
      <div className="mt-1 text-xs text-slate-400">{sub}</div>
    </div>
  );
}

function QuickLink({
  href,
  title,
  desc,
}: {
  href: string;
  title: string;
  desc: string;
}) {
  return (
    <Link
      href={href}
      className="flex items-center justify-between rounded-lg border border-slate-800 bg-slate-950/60 p-3 hover:border-emerald-500/40 transition-colors"
    >
      <div>
        <div className="text-sm font-medium text-slate-100">{title}</div>
        <div className="text-xs text-slate-400 mt-0.5">{desc}</div>
      </div>
      <ArrowRight className="h-4 w-4 text-slate-500 shrink-0" />
    </Link>
  );
}
