export type UserRole = "student" | "teacher" | "admin";

export type User = {
  id: string;
  email: string;
  full_name: string;
  role: UserRole;
};

export type Course = {
  id: string;
  title: string;
  slug: string;
  description: string;
  subject: string;
  difficulty: string;
  thumbnail_url?: string | null;
  published: boolean;
  lessons: Lesson[];
};

export type Lesson = {
  id: string;
  title: string;
  content: string;
  topic_tags: string[];
  position: number;
};

export type Recommendation = {
  course_id: string;
  title: string;
  subject: string;
  difficulty: string;
  score: number;
  reason: string;
  algorithm: string;
};

export type AnalyticsSummary = {
  completed_lessons: number;
  average_score: number;
  weak_topics: string[];
  predicted_completion_probability: number;
  total_learning_minutes: number;
};

export type TutorAnswer = {
  answer: string;
  confidence: number;
  citations: Array<{
    source_title: string;
    source_url?: string | null;
    page_number?: number | null;
    snippet: string;
  }>;
};

