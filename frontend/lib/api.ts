import type { AnalyticsSummary, Course, Recommendation, TutorAnswer, User } from "@/lib/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

type LoginResponse = {
  access_token: string;
  user: User;
};

export function getToken() {
  if (typeof window === "undefined") return null;
  return window.localStorage.getItem("learning_token");
}

export function setSession(token: string, user: User) {
  window.localStorage.setItem("learning_token", token);
  window.localStorage.setItem("learning_user", JSON.stringify(user));
}

export function getStoredUser(): User | null {
  if (typeof window === "undefined") return null;
  const value = window.localStorage.getItem("learning_user");
  return value ? (JSON.parse(value) as User) : null;
}

export function clearSession() {
  window.localStorage.removeItem("learning_token");
  window.localStorage.removeItem("learning_user");
}

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const token = getToken();
  const headers = new Headers(init.headers);
  headers.set("Content-Type", "application/json");
  if (token) headers.set("Authorization", `Bearer ${token}`);
  const response = await fetch(`${API_URL}${path}`, { ...init, headers });
  if (!response.ok) {
    throw new Error(await response.text());
  }
  return response.json() as Promise<T>;
}

export const api = {
  login: (email: string, password: string) =>
    request<LoginResponse>("/api/v1/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password })
    }),
  courses: () => request<Course[]>("/api/v1/courses"),
  studentDashboard: () =>
    request<{
      analytics: AnalyticsSummary;
      recommended_courses: Recommendation[];
      recommended_quizzes: string[];
      mentor_message: string;
    }>("/api/v1/dashboards/student"),
  teacherDashboard: () =>
    request<{
      total_students: number;
      course_metrics: Array<{ course_title: string; enrolled_students: number; average_progress: number; weak_topics: string[] }>;
      interventions: string[];
    }>("/api/v1/dashboards/teacher"),
  askTutor: (question: string, courseId?: string) =>
    request<TutorAnswer>("/api/v1/tutor/ask", {
      method: "POST",
      body: JSON.stringify({ question, course_id: courseId })
    }),
  recommendations: () => request<Recommendation[]>("/api/v1/recommendations/courses")
};

