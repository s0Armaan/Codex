'use client';

import Link from 'next/link';
import { BookOpen, LayoutDashboard } from 'lucide-react';

export function Sidebar() {
  return (
    <aside className="w-64 border-r border-white/10 bg-card/40 p-6">
      <h1 className="text-xl font-semibold tracking-tight">Academic OS</h1>
      <nav className="mt-8 space-y-2">
        <Link className="flex items-center gap-2 rounded-lg px-3 py-2 hover:bg-white/5" href="/dashboard">
          <LayoutDashboard size={18} /> Dashboard
        </Link>
        <Link className="flex items-center gap-2 rounded-lg px-3 py-2 hover:bg-white/5" href="/study-automation">
          <BookOpen size={18} /> Study Automation
        </Link>
      </nav>
    </aside>
  );
}
