"use client";

import { useEffect, useState } from "react";
import Image from "next/image";
import { BookOpen, CheckCircle2, FileText, PlayCircle } from "lucide-react";

import { AppShell } from "@/components/app-shell";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { api } from "@/lib/api";
import type { Course } from "@/lib/types";

const fallbackCourse: Course = {
  id: "demo",
  title: "Applied AI with Python",
  slug: "applied-ai-python-demo",
  description: "Build practical AI applications with embeddings, retrieval, evaluation, and deployment.",
  subject: "AI",
  difficulty: "beginner",
  thumbnail_url: "https://images.unsplash.com/photo-1677442136019-21780ecad995",
  published: true,
  lessons: [
    {
      id: "lesson-1",
      title: "Retrieval Augmented Generation",
      content: "RAG combines semantic search over trusted course content with a language model answer.",
      topic_tags: ["RAG", "Embeddings", "Semantic Search"],
      position: 1
    }
  ]
};

export default function CoursePage() {
  const [course, setCourse] = useState<Course>(fallbackCourse);

  useEffect(() => {
    api.courses().then((courses) => setCourse(courses[0] ?? fallbackCourse)).catch(() => setCourse(fallbackCourse));
  }, []);

  return (
    <AppShell>
      <section className="grid gap-6 xl:grid-cols-[1fr_0.7fr]">
        <div>
          <div className="relative h-72 overflow-hidden rounded-lg border border-border">
            <Image src={course.thumbnail_url ?? fallbackCourse.thumbnail_url!} alt={course.title} fill className="object-cover" priority />
            <div className="absolute inset-0 bg-slate-950/35" />
            <div className="absolute bottom-6 left-6 max-w-2xl text-white">
              <p className="text-sm uppercase tracking-wide">{course.subject}</p>
              <h1 className="mt-2 text-4xl font-semibold tracking-normal">{course.title}</h1>
              <p className="mt-3 text-white/88">{course.description}</p>
            </div>
          </div>
          <Card className="mt-4">
            <CardHeader>
              <CardTitle>Lessons</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              {course.lessons.map((lesson) => (
                <div key={lesson.id} className="flex items-start gap-3 rounded-md border border-border p-4">
                  <CheckCircle2 className="mt-1 h-5 w-5 text-primary" />
                  <div>
                    <p className="font-medium">{lesson.title}</p>
                    <p className="mt-1 text-sm text-muted-foreground">{lesson.content}</p>
                    <div className="mt-3 flex flex-wrap gap-2">
                      {lesson.topic_tags.map((tag) => (
                        <span key={tag} className="rounded-md bg-muted px-2 py-1 text-xs">
                          {tag}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </CardContent>
          </Card>
        </div>
        <div className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle>Course Tools</CardTitle>
            </CardHeader>
            <CardContent className="grid gap-2">
              <Button variant="outline">
                <PlayCircle className="h-4 w-4" />
                Continue video
              </Button>
              <Button variant="outline">
                <FileText className="h-4 w-4" />
                Open notes
              </Button>
              <Button>
                <BookOpen className="h-4 w-4" />
                Generate quiz
              </Button>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle>Progress</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="h-2 rounded-sm bg-muted">
                <div className="h-2 w-[58%] rounded-sm bg-primary" />
              </div>
              <p className="mt-2 text-sm text-muted-foreground">58% complete</p>
            </CardContent>
          </Card>
        </div>
      </section>
    </AppShell>
  );
}

