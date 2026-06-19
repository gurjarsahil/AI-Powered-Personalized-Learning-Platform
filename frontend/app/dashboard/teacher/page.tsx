"use client";

import { useEffect, useState } from "react";
import { BarChart3, FileUp, UsersRound } from "lucide-react";

import { AppShell } from "@/components/app-shell";
import { MetricCard } from "@/components/metric-card";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { api } from "@/lib/api";

type TeacherDashboard = {
  total_students: number;
  course_metrics: Array<{ course_title: string; enrolled_students: number; average_progress: number; weak_topics: string[] }>;
  interventions: string[];
};

export default function TeacherDashboardPage() {
  const [data, setData] = useState<TeacherDashboard | null>(null);

  useEffect(() => {
    api.teacherDashboard().then(setData).catch(() => {
      setData({
        total_students: 128,
        course_metrics: [
          { course_title: "Applied AI with Python", enrolled_students: 64, average_progress: 58, weak_topics: ["RAG", "Evaluation"] },
          { course_title: "Data Engineering Basics", enrolled_students: 42, average_progress: 71, weak_topics: ["Indexes"] }
        ],
        interventions: ["Assign remedial quiz for RAG", "Review students inactive for 7 days"]
      });
    });
  }, []);

  return (
    <AppShell>
      <div className="mb-6 flex flex-col justify-between gap-4 md:flex-row md:items-end">
        <div>
          <h1 className="text-2xl font-semibold">Teacher Dashboard</h1>
          <p className="mt-1 text-sm text-muted-foreground">Course health, learner performance, and intervention queues.</p>
        </div>
        <Button>
          <FileUp className="h-4 w-4" />
          Upload material
        </Button>
      </div>

      <section className="grid gap-4 md:grid-cols-3">
        <MetricCard title="Students" value={`${data?.total_students ?? 0}`} helper="Across your courses" />
        <MetricCard title="Active courses" value={`${data?.course_metrics.length ?? 0}`} helper="Published learning paths" />
        <MetricCard title="Interventions" value={`${data?.interventions.length ?? 0}`} helper="Suggested actions" />
      </section>

      <section className="mt-6 grid gap-4 xl:grid-cols-[1fr_0.7fr]">
        <Card>
          <CardHeader>
            <CardTitle>Course Analytics</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {data?.course_metrics.map((course) => (
              <div key={course.course_title} className="rounded-md border border-border p-4">
                <div className="flex items-center justify-between gap-4">
                  <div className="flex items-center gap-2">
                    <BarChart3 className="h-4 w-4 text-primary" />
                    <p className="font-medium">{course.course_title}</p>
                  </div>
                  <p className="text-sm text-muted-foreground">{course.enrolled_students} students</p>
                </div>
                <div className="mt-4 h-2 rounded-sm bg-muted">
                  <div className="h-2 rounded-sm bg-primary" style={{ width: `${Math.min(100, course.average_progress)}%` }} />
                </div>
                <p className="mt-2 text-sm text-muted-foreground">{Math.round(course.average_progress)}% average progress</p>
              </div>
            ))}
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle>Interventions</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {data?.interventions.map((item) => (
              <div key={item} className="flex gap-3 rounded-md border border-border p-3 text-sm">
                <UsersRound className="h-4 w-4 text-primary" />
                {item}
              </div>
            ))}
          </CardContent>
        </Card>
      </section>
    </AppShell>
  );
}

