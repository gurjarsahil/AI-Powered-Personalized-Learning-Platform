"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowRight, BookOpen, Brain, LineChart, Target } from "lucide-react";

import { AppShell } from "@/components/app-shell";
import { MetricCard } from "@/components/metric-card";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { api } from "@/lib/api";
import type { AnalyticsSummary, Recommendation } from "@/lib/types";

type Dashboard = {
  analytics: AnalyticsSummary;
  recommended_courses: Recommendation[];
  recommended_quizzes: string[];
  mentor_message: string;
};

export default function StudentDashboardPage() {
  const [data, setData] = useState<Dashboard | null>(null);

  useEffect(() => {
    api.studentDashboard().then(setData).catch(() => {
      setData({
        analytics: {
          completed_lessons: 4,
          average_score: 78,
          weak_topics: ["Embeddings", "Evaluation"],
          predicted_completion_probability: 0.72,
          total_learning_minutes: 185
        },
        recommended_courses: [
          {
            course_id: "demo",
            title: "Applied AI with Python",
            subject: "AI",
            difficulty: "beginner",
            score: 0.91,
            reason: "Recommended because it matches your interest in AI.",
            algorithm: "hybrid"
          }
        ],
        recommended_quizzes: ["RAG fundamentals", "Vector search check", "Prompt quality review"],
        mentor_message: "Spend 20 minutes on embeddings, then ask the AI tutor to explain missed quiz answers with sources."
      });
    });
  }, []);

  const analytics = data?.analytics;

  return (
    <AppShell>
      <div className="mb-6 flex flex-col justify-between gap-4 md:flex-row md:items-end">
        <div>
          <h1 className="text-2xl font-semibold">Student Dashboard</h1>
          <p className="mt-1 text-sm text-muted-foreground">Your adaptive plan, tutor prompts, and recommended next steps.</p>
        </div>
        <Button asChild>
          <Link href="/tutor">
            <Brain className="h-4 w-4" />
            Ask mentor
          </Link>
        </Button>
      </div>

      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricCard title="Completed lessons" value={`${analytics?.completed_lessons ?? 0}`} helper="Across active courses" />
        <MetricCard title="Average score" value={`${analytics?.average_score ?? 0}%`} helper="Quiz and practice results" />
        <MetricCard title="Completion forecast" value={`${Math.round((analytics?.predicted_completion_probability ?? 0) * 100)}%`} helper="Based on activity" />
        <MetricCard title="Learning time" value={`${analytics?.total_learning_minutes ?? 0}m`} helper="Tracked this cycle" />
      </section>

      <section className="mt-6 grid gap-4 xl:grid-cols-[1fr_0.8fr]">
        <Card>
          <CardHeader>
            <CardTitle>Recommended Courses</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {data?.recommended_courses.map((course) => (
              <div key={course.course_id} className="flex flex-col gap-3 rounded-md border border-border p-4 md:flex-row md:items-center md:justify-between">
                <div>
                  <div className="flex items-center gap-2">
                    <BookOpen className="h-4 w-4 text-primary" />
                    <p className="font-medium">{course.title}</p>
                  </div>
                  <p className="mt-1 text-sm text-muted-foreground">{course.reason}</p>
                </div>
                <Button variant="outline" asChild>
                  <Link href={`/courses/${course.course_id}`}>
                    Open
                    <ArrowRight className="h-4 w-4" />
                  </Link>
                </Button>
              </div>
            ))}
          </CardContent>
        </Card>

        <div className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle>Weak Topics</CardTitle>
            </CardHeader>
            <CardContent className="flex flex-wrap gap-2">
              {(analytics?.weak_topics.length ? analytics.weak_topics : ["No weak topics yet"]).map((topic) => (
                <span key={topic} className="rounded-md border border-border bg-muted px-3 py-2 text-sm">
                  {topic}
                </span>
              ))}
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle>AI Mentor</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex gap-3">
                <Target className="mt-1 h-5 w-5 text-primary" />
                <p className="text-sm leading-6 text-muted-foreground">{data?.mentor_message}</p>
              </div>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle>Recommended Quizzes</CardTitle>
            </CardHeader>
            <CardContent className="space-y-2">
              {data?.recommended_quizzes.map((quiz) => (
                <div key={quiz} className="flex items-center gap-2 text-sm">
                  <LineChart className="h-4 w-4 text-primary" />
                  {quiz}
                </div>
              ))}
            </CardContent>
          </Card>
        </div>
      </section>
    </AppShell>
  );
}

