"use client";

import Image from "next/image";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { Bot, KeyRound } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { api, setSession } from "@/lib/api";

const demoUsers = [
  ["student@example.com", "Student"],
  ["teacher@example.com", "Teacher"],
  ["admin@example.com", "Admin"]
];

export default function LoginPage() {
  const router = useRouter();
  const [email, setEmail] = useState("student@example.com");
  const [password, setPassword] = useState("Password123!");
  const [error, setError] = useState("");

  async function submit() {
    setError("");
    try {
      const result = await api.login(email, password);
      setSession(result.access_token, result.user);
      router.push(result.user.role === "teacher" ? "/dashboard/teacher" : "/dashboard/student");
    } catch {
      setError("Login failed. Start the backend or use a seeded demo account.");
    }
  }

  return (
    <main className="grid min-h-screen lg:grid-cols-[1.1fr_0.9fr]">
      <section className="relative hidden overflow-hidden lg:block">
        <Image
          src="https://images.unsplash.com/photo-1516321318423-f06f85e504b3"
          alt="Learner working on a laptop"
          fill
          className="object-cover"
          priority
        />
        <div className="absolute inset-0 bg-slate-950/45" />
        <div className="absolute bottom-12 left-12 max-w-2xl text-white">
          <div className="mb-5 flex h-12 w-12 items-center justify-center rounded-md bg-white/15 backdrop-blur">
            <Bot className="h-7 w-7" />
          </div>
          <h1 className="text-5xl font-semibold tracking-normal">AI Learning Platform</h1>
          <p className="mt-4 max-w-xl text-lg text-white/86">
            Course delivery, adaptive assessments, progress analytics, and a cited AI tutor in one workspace.
          </p>
        </div>
      </section>
      <section className="flex items-center justify-center p-6">
        <Card className="w-full max-w-md">
          <CardHeader>
            <CardTitle>Sign in</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-3 gap-2">
              {demoUsers.map(([value, label]) => (
                <Button key={value} variant="outline" onClick={() => setEmail(value)}>
                  {label}
                </Button>
              ))}
            </div>
            <Input value={email} onChange={(event) => setEmail(event.target.value)} placeholder="Email" />
            <Input value={password} onChange={(event) => setPassword(event.target.value)} placeholder="Password" type="password" />
            {error ? <p className="text-sm text-red-700">{error}</p> : null}
            <Button className="w-full" onClick={submit}>
              <KeyRound className="h-4 w-4" />
              Continue
            </Button>
          </CardContent>
        </Card>
      </section>
    </main>
  );
}

