"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Briefcase,
  Building2,
  Compass,
  LayoutDashboard,
  ShieldCheck,
  Users,
} from "lucide-react";

import { cn } from "@/lib/utils";

const NAV_ITEMS = [
  { href: "/", label: "Overview", icon: LayoutDashboard },
  { href: "/tracker", label: "Applications", icon: Briefcase },
  { href: "/truth-check", label: "Truth & JD Fit", icon: ShieldCheck },
  { href: "/referrals", label: "Referral CRM", icon: Users },
  { href: "/jobs", label: "Curated & Peer Jobs", icon: Compass },
  { href: "/companies", label: "Company & Rounds", icon: Building2 },
];

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="min-h-screen flex bg-slate-950 text-slate-100">
      <aside className="w-64 shrink-0 border-r border-slate-800 bg-slate-900/70 p-5 flex flex-col justify-between">
        <div>
          <div className="mb-8 px-2">
            <span className="text-xl font-bold tracking-tight text-emerald-400">
              helpGrow
            </span>
            <p className="text-xs text-slate-400 mt-1">
              Honest Job Search OS
            </p>
          </div>
          <nav className="space-y-1.5">
            {NAV_ITEMS.map((item) => {
              const Icon = item.icon;
              const active = pathname === item.href;
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={cn(
                    "flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-colors",
                    active
                      ? "bg-emerald-500/15 text-emerald-300 border border-emerald-500/30"
                      : "text-slate-300 hover:bg-slate-800 hover:text-white"
                  )}
                >
                  <Icon className="h-4 w-4 shrink-0" />
                  <span>{item.label}</span>
                </Link>
              );
            })}
          </nav>
        </div>

        <div className="rounded-lg border border-slate-800 bg-slate-900 p-3 text-xs text-slate-400">
          <p className="font-medium text-slate-200">Zero-Fluff Principle</p>
          <p className="mt-1">
            No promoted listings. Hard eligibility checks before you apply.
          </p>
        </div>
      </aside>

      <main className="flex-1 min-w-0 p-6 md:p-8 overflow-y-auto">
        <div className="mx-auto max-w-6xl">{children}</div>
      </main>
    </div>
  );
}
