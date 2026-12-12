export type LessonStatus = "not_started" | "in_progress" | "completed" | "to_review";

export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  full_name: string;
}

export interface LessonSummary {
  id: number;
  title: string;
  summary: string;
  order: number;
  estimated_duration_minutes: number;
  difficulty: string;
  requires_validation: boolean;
}

export interface Module {
  id: number;
  course: number;
  title: string;
  description: string;
  order: number;
  estimated_duration_minutes: number;
  level: string;
  lessons_count: number;
  lessons: LessonSummary[];
}

export interface Course {
  id: number;
  title: string;
  description: string;
  level: string;
  status: string;
  modules_count: number;
  modules: Module[];
}

export interface LessonExercise {
  id: number;
  title: string;
  statement: string;
  objective?: string;
  instructions?: string;
  example?: string;
  constraints?: string;
  starter_code?: string;
  difficulty: string;
  exercise_type: string;
  hints?: string[];
  order: number;
  is_guided: boolean;
}

export interface LessonQuizQuestion {
  id: number;
  statement: string;
  question_type: string;
  options: Array<{ value: string | boolean; label: string }>;
  order: number;
  points: number;
}

export interface LessonQuiz {
  id: number;
  title: string;
  description: string;
  duration_minutes?: number;
  passing_score: number;
  questions_count: number;
  questions: LessonQuizQuestion[];
}

export interface Lesson {
  id: number;
  module: number;
  module_title: string;
  module_order: number;
  title: string;
  summary: string;
  objectives: string[];
  prerequisites: string[];
  content: Record<string, unknown>;
  order: number;
  estimated_duration_minutes: number;
  difficulty: string;
  requires_validation: boolean;
  exercises?: LessonExercise[];
  quizzes?: LessonQuiz[];
}

export interface ModuleProgress {
  id: number;
  order: number;
  title: string;
  level: string;
  lessons_total: number;
  lessons_completed: number;
  percent: number;
}

export interface ResumeLesson {
  id: number;
  title: string;
  order: number;
  module_id: number;
  module_title: string;
  module_order: number;
  percent?: number;
}

export interface RecentActivity {
  id: number;
  type: string;
  title: string;
  module_title: string;
  status: LessonStatus;
  updated_at: string;
}

export interface ProgressStatistics {
  total_lessons: number;
  completed_lessons: number;
  in_progress_lessons: number;
  to_review_lessons: number;
  completion_rate: number;
  study_seconds: number;
  exam_date: string;
  exam_goal: string;
  modules_count?: number;
  exercise_success_rate?: number;
  average_quiz_score?: number;
  module_progress?: ModuleProgress[];
  resume_lesson?: ResumeLesson | null;
  recent_activity?: RecentActivity[];
}

export interface AuthTokens {
  access: string;
  refresh: string;
}
