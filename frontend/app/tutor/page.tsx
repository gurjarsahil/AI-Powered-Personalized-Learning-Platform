"use client";

import { useState } from "react";
import { Bot, Send, Sparkles } from "lucide-react";

import { AppShell } from "@/components/app-shell";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";
import { api } from "@/lib/api";
import type { TutorAnswer } from "@/lib/types";

export default function TutorPage() {
  const [question, setQuestion] = useState("Explain retrieval augmented generation with source citations.");
  const [answer, setAnswer] = useState<TutorAnswer | null>(null);
  const [loading, setLoading] = useState(false);

  async function ask() {
    setLoading(true);
    try {
      setAnswer(await api.askTutor(question));
    } catch {
      setAnswer({
        answer:
          "The tutor is ready, but the backend is not reachable from this screen. Once Docker is running, this panel will answer from course chunks and return citations.",
        confidence: 0.5,
        citations: []
      });
    } finally {
      setLoading(false);
    }
  }

  return (
    <AppShell>
      <div className="mb-6">
        <h1 className="text-2xl font-semibold">AI Tutor</h1>
        <p className="mt-1 text-sm text-muted-foreground">Ask course-aware questions and review citations from uploaded materials.</p>
      </div>
      <section className="grid gap-4 xl:grid-cols-[0.8fr_1.2fr]">
        <Card>
          <CardHeader>
            <CardTitle>Question</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <Textarea value={question} onChange={(event) => setQuestion(event.target.value)} />
            <Button onClick={ask} disabled={loading}>
              <Send className="h-4 w-4" />
              {loading ? "Thinking" : "Ask tutor"}
            </Button>
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle>Answer</CardTitle>
          </CardHeader>
          <CardContent>
            {answer ? (
              <div className="space-y-5">
                <div className="flex gap-3 rounded-md border border-border bg-muted p-4">
                  <Bot className="mt-1 h-5 w-5 text-primary" />
                  <p className="text-sm leading-6">{answer.answer}</p>
                </div>
                <div>
                  <div className="mb-2 flex items-center gap-2 text-sm font-medium">
                    <Sparkles className="h-4 w-4 text-primary" />
                    Confidence {Math.round(answer.confidence * 100)}%
                  </div>
                  <div className="space-y-2">
                    {answer.citations.map((citation, index) => (
                      <div key={`${citation.source_title}-${index}`} className="rounded-md border border-border p-3 text-sm">
                        <p className="font-medium">{citation.source_title}</p>
                        <p className="mt-1 text-muted-foreground">{citation.snippet}</p>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            ) : (
              <p className="text-sm text-muted-foreground">Ask a question to generate a cited answer.</p>
            )}
          </CardContent>
        </Card>
      </section>
    </AppShell>
  );
}

