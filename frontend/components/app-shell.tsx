"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { BookOpen, Bot, GraduationCap, LayoutDashboard, LogOut, Settings, UserRound } from "lucide-react";

import { Button } from "@/components/ui/button";
import { clearSession, getStoredUser } from "@/lib/api";

const navItems = [
  { href: "/dashboard/student", label: "Student", icon: GraduationCap },
  { href: "/dashboard/teacher", label: "Teacher", icon: LayoutDashboard },
  { href: "/tutor", label: "AI Tutor", icon: Bot },
  { href: "/courses/demo", label: "Courses", icon: BookOpen }
];

export function AppShell({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const user = getStoredUser();

  return (
    <main className="min-h-screen">
      <aside className="fixed inset-y-0 left-0 hidden w-64 border-r border-border bg-white lg:block">
        <div className="flex h-16 items-center gap-2 border-b border-border px-5">
          <div className="flex h-9 w-9 items-center justify-center rounded-md bg-primary text-primary-foreground">
            <Bot className="h-5 w-5" />
          </div>
          <div>
            <p className="text-sm font-semibold">AI Learning</p>
            <p className="text-xs text-muted-foreground">Tutor + courses</p>
          </div>
        </div>
        <nav className="space-y-1 p-3">
          {navItems.map((item) => (
            <Link key={item.href} href={item.href} className="flex h-10 items-center gap-3 rounded-md px-3 text-sm hover:bg-muted">
              <item.icon className="h-4 w-4" />
              {item.label}
            </Link>
          ))}
        </nav>
      </aside>
      <section className="lg:pl-64">
        <header className="sticky top-0 z-10 flex h-16 items-center justify-between border-b border-border bg-white px-4 lg:px-6">
          <div className="flex items-center gap-3">
            <UserRound className="h-5 w-5 text-primary" />
            <div>
              <p className="text-sm font-semibold">{user?.full_name ?? "Demo Learner"}</p>
              <p className="text-xs capitalize text-muted-foreground">{user?.role ?? "student"}</p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <Button variant="ghost" size="icon" title="Settings">
              <Settings className="h-4 w-4" />
            </Button>
            <Button
              variant="outline"
              onClick={() => {
                clearSession();
                router.push("/login");
              }}
            >
              <LogOut className="h-4 w-4" />
              Sign out
            </Button>
          </div>
        </header>
        <div className="p-4 lg:p-6">{children}</div>
        <footer className="border-t border-border px-4 py-5 text-center text-sm text-muted-foreground lg:px-6">
          Made with love by <span className="text-red-600">♥</span> Lihas
        </footer>
      </section>
    </main>
  );
}
