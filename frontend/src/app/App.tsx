import { Navigate, Route, Routes } from "react-router-dom";
import { ProtectedRoute } from "./ProtectedRoute";
import { AppLayout } from "@/layouts/AppLayout";
import { LoginPage } from "@/pages/LoginPage";
import { DashboardPage } from "@/pages/DashboardPage";
import { CoursesPage } from "@/pages/CoursesPage";
import { ModuleDetailPage } from "@/pages/ModuleDetailPage";
import { LessonPage } from "@/pages/LessonPage";
import { TeacherPage } from "@/pages/TeacherPage";
import { CodeLabPage } from "@/pages/CodeLabPage";
import { ExercisesPage } from "@/pages/ExercisesPage";
import { ExerciseDetailPage } from "@/pages/ExerciseDetailPage";
import { QuizzesPage } from "@/pages/QuizzesPage";
import { QuizPlayPage } from "@/pages/QuizPlayPage";
import { ExamsPage } from "@/pages/ExamsPage";
import { ExamPlayPage } from "@/pages/ExamPlayPage";
import { ProgressPage } from "@/pages/ProgressPage";
import { SettingsPage } from "@/pages/SettingsPage";

export function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route element={<ProtectedRoute />}>
        <Route element={<AppLayout />}>
          <Route path="/" element={<Navigate to="/dashboard" replace />} />
          <Route path="/dashboard" element={<DashboardPage />} />
          <Route path="/courses" element={<CoursesPage />} />
          <Route path="/courses/:courseId/modules/:moduleId" element={<ModuleDetailPage />} />
          <Route path="/learn/:lessonId" element={<LessonPage />} />
          <Route path="/teacher" element={<TeacherPage />} />
          <Route path="/code-lab" element={<CodeLabPage />} />
          <Route path="/exercises" element={<ExercisesPage />} />
          <Route path="/exercises/:exerciseId" element={<ExerciseDetailPage />} />
          <Route path="/quizzes" element={<QuizzesPage />} />
          <Route path="/quizzes/:quizId" element={<QuizPlayPage />} />
          <Route path="/exams" element={<ExamsPage />} />
          <Route path="/exams/:examId" element={<ExamPlayPage />} />
          <Route path="/progress" element={<ProgressPage />} />
          <Route path="/settings" element={<SettingsPage />} />
        </Route>
      </Route>
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}
