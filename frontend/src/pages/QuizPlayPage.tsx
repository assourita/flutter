import { useMutation, useQuery } from "@tanstack/react-query";
import { useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  ArrowLeft,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Flag,
  XCircle,
} from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { Skeleton } from "@/components/ui/Skeleton";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

type QuizOption = { value: string | boolean | number; label: string };

type QuizQuestion = {
  id: number;
  statement: string;
  question_type?: string;
  options?: QuizOption[];
  points?: number;
};

type QuizResultDetail = {
  question_id: number;
  correct: boolean;
  explanation?: string;
  statement?: string;
};

const typeLabel: Record<string, string> = {
  mcq: "QCM",
  true_false: "Vrai / Faux",
  predict: "Prédiction",
  find_error: "Trouver l’erreur",
  short: "Réponse courte",
};

function normalizeOptions(raw: unknown): QuizOption[] {
  if (!Array.isArray(raw)) return [];
  return raw
    .map((item, index) => {
      if (item && typeof item === "object" && "label" in item) {
        const opt = item as QuizOption;
        return { value: opt.value ?? index, label: String(opt.label) };
      }
      return { value: index, label: String(item) };
    })
    .filter((o) => o.label.trim().length > 0);
}

export function QuizPlayPage() {
  const { quizId } = useParams();
  const { openMobileNav } = usePageChrome();
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, unknown>>({});
  const [result, setResult] = useState<{
    percentage: number;
    score: number;
    max_score: number;
    details?: QuizResultDetail[];
  } | null>(null);

  const query = useQuery({
    queryKey: ["quiz", quizId],
    queryFn: async () => {
      const { data } = await api.get(`/quizzes/${quizId}/`);
      return data;
    },
    enabled: Boolean(quizId),
  });

  const questions: QuizQuestion[] = query.data?.questions || [];
  const current = questions[index];
  const answeredCount = useMemo(
    () => questions.filter((q) => answers[String(q.id)] !== undefined).length,
    [answers, questions],
  );
  const progress = useMemo(
    () => (questions.length ? Math.round(((index + 1) / questions.length) * 100) : 0),
    [index, questions.length],
  );

  const submitMutation = useMutation({
    mutationFn: async () => {
      const { data } = await api.post(`/quizzes/${quizId}/submit/`, { answers });
      return data;
    },
    onSuccess: setResult,
  });

  if (result) {
    const details = result.details || [];
    const correctCount = details.filter((d) => d.correct).length;

    return (
      <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
        <AppHeader title="Résultats du quiz" onMenuClick={openMobileNav} />

        <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[280px_minmax(0,1fr)]">
          <Card className="flex min-h-0 flex-col overflow-hidden p-4">
            <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
              Score
            </div>
            <div className="mt-3 text-4xl font-semibold">{result.percentage}%</div>
            <p className="mt-2 text-sm text-secondary">
              {result.score}/{result.max_score} points · {correctCount}/
              {details.length || questions.length} correctes
            </p>
            <ProgressBar
              className="mt-4"
              value={result.percentage}
              barClassName={result.percentage >= (query.data?.passing_score || 70) ? "bg-success" : undefined}
            />
            <Badge
              className="mt-4 w-fit"
              tone={result.percentage >= (query.data?.passing_score || 70) ? "success" : "warning"}
            >
              {result.percentage >= (query.data?.passing_score || 70)
                ? "Seuil atteint"
                : "Sous le seuil"}
            </Badge>
            <div className="mt-auto space-y-2 border-t border-border pt-4">
              <Link to="/quizzes" className="block text-sm font-medium text-primary">
                ← Retour aux quiz
              </Link>
              <Link to="/teacher" className="block text-sm font-medium text-primary">
                Réviser avec le professeur →
              </Link>
            </div>
          </Card>

          <Card className="flex min-h-0 flex-col overflow-hidden p-4">
            <div className="shrink-0 border-b border-border pb-3 text-sm font-semibold">
              Détail des réponses
            </div>
            <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
              {details.map((item, i) => (
                <div
                  key={item.question_id}
                  className="rounded-2xl border border-border bg-background px-4 py-3"
                >
                  <div className="flex items-center justify-between gap-3">
                    <span className="text-xs text-secondary">Q{i + 1}</span>
                    <Badge tone={item.correct ? "success" : "error"}>
                      <span className="inline-flex items-center gap-1">
                        {item.correct ? <CheckCircle2 size={12} /> : <XCircle size={12} />}
                        {item.correct ? "Correct" : "Incorrect"}
                      </span>
                    </Badge>
                  </div>
                  {item.statement ? (
                    <p className="mt-2 text-sm font-medium">{item.statement}</p>
                  ) : null}
                  {item.explanation ? (
                    <p className="mt-1.5 text-sm leading-6 text-secondary">{item.explanation}</p>
                  ) : null}
                </div>
              ))}
            </div>
          </Card>
        </div>
      </div>
    );
  }

  return (
    <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
      <AppHeader
        title={query.data?.title || "Quiz"}
        subtitle={`${answeredCount}/${questions.length || 0} répondues`}
        onMenuClick={openMobileNav}
      />

      {query.isLoading ? (
        <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[220px_minmax(0,1fr)]">
          <Skeleton className="h-full" />
          <Skeleton className="h-full" />
        </div>
      ) : (
        <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[220px_minmax(0,1fr)]">
          <div className="space-y-2 lg:hidden">
            <div className="flex items-center justify-between gap-2">
              <Link
                to="/quizzes"
                className="inline-flex items-center gap-1 text-xs font-medium text-secondary"
              >
                <ArrowLeft size={14} />
                Quiz
              </Link>
              <span className="text-xs text-secondary">
                {Math.min(index + 1, questions.length || 1)}/{questions.length || 0}
              </span>
            </div>
            <ProgressBar value={progress} />
            <div className="flex gap-1.5 overflow-x-auto pb-1">
              {questions.map((q, i) => {
                const answered = answers[String(q.id)] !== undefined;
                const active = i === index;
                return (
                  <button
                    key={q.id}
                    type="button"
                    onClick={() => setIndex(i)}
                    className={cn(
                      "h-9 w-9 shrink-0 rounded-lg text-xs font-medium",
                      active
                        ? "bg-primary text-white"
                        : answered
                          ? "bg-primary-soft text-primary"
                          : "bg-background text-secondary",
                    )}
                  >
                    {i + 1}
                  </button>
                );
              })}
            </div>
          </div>

          <aside className="hidden min-h-0 flex-col gap-3 overflow-hidden lg:flex">
            <Card className="shrink-0 p-4">
              <Link
                to="/quizzes"
                className="inline-flex items-center gap-1 text-xs font-medium text-secondary hover:text-primary"
              >
                <ArrowLeft size={14} />
                Liste des quiz
              </Link>
              <div className="mt-3 text-xs text-secondary">
                Question {Math.min(index + 1, questions.length || 1)} / {questions.length || 0}
              </div>
              <ProgressBar className="mt-2" value={progress} />
            </Card>

            <Card className="flex min-h-0 flex-1 flex-col overflow-hidden p-4">
              <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
                Navigation
              </div>
              <div className="mt-3 grid min-h-0 flex-1 grid-cols-5 content-start gap-1.5 overflow-y-auto pr-1">
                {questions.map((q, i) => {
                  const answered = answers[String(q.id)] !== undefined;
                  const active = i === index;
                  return (
                    <button
                      key={q.id}
                      type="button"
                      onClick={() => setIndex(i)}
                      className={cn(
                        "aspect-square rounded-lg text-xs font-medium transition",
                        active
                          ? "bg-primary text-white"
                          : answered
                            ? "bg-primary-soft text-primary"
                            : "bg-background text-secondary hover:bg-surface",
                      )}
                    >
                      {i + 1}
                    </button>
                  );
                })}
              </div>
              <Button
                className="mt-3 w-full"
                variant="soft"
                onClick={() => submitMutation.mutate()}
                disabled={submitMutation.isPending || questions.length === 0}
              >
                <Flag size={15} />
                {submitMutation.isPending ? "Envoi…" : "Terminer"}
              </Button>
            </Card>
          </aside>

          <Card className="flex min-h-0 flex-col overflow-hidden p-4">
            {current ? (
              <>
                <div className="flex shrink-0 flex-wrap items-center gap-2 border-b border-border pb-3">
                  <Badge tone="neutral">
                    {typeLabel[current.question_type || ""] || current.question_type || "Question"}
                  </Badge>
                  <Badge tone="primary">{current.points ?? 1} pt</Badge>
                  {answers[String(current.id)] !== undefined ? (
                    <Badge tone="success" className="ml-auto">
                      Répondu
                    </Badge>
                  ) : (
                    <Badge tone="warning" className="ml-auto">
                      En attente
                    </Badge>
                  )}
                </div>

                <div className="mt-4 min-h-0 flex-1 overflow-y-auto pr-1">
                  <h2 className="text-lg font-semibold leading-7">{current.statement}</h2>
                  <div className="mt-5 space-y-2">
                    {normalizeOptions(current.options).map((option) => {
                      const selected = answers[String(current.id)] === option.value;
                      return (
                        <button
                          key={String(option.value)}
                          type="button"
                          className={cn(
                            "block w-full rounded-xl border px-4 py-3 text-left text-sm transition",
                            selected
                              ? "border-primary bg-primary-soft"
                              : "border-border bg-background hover:border-primary",
                          )}
                          onClick={() =>
                            setAnswers((prev) => ({
                              ...prev,
                              [String(current.id)]: option.value,
                            }))
                          }
                        >
                          {option.label}
                        </button>
                      );
                    })}
                  </div>
                </div>

                <div className="mt-4 flex shrink-0 flex-wrap gap-2 border-t border-border pt-3">
                  <Button
                    variant="secondary"
                    disabled={index === 0}
                    onClick={() => setIndex((v) => Math.max(0, v - 1))}
                  >
                    <ChevronLeft size={16} />
                    Précédent
                  </Button>
                  {index < questions.length - 1 ? (
                    <Button onClick={() => setIndex((v) => v + 1)}>
                      Suivant
                      <ChevronRight size={16} />
                    </Button>
                  ) : (
                    <Button
                      onClick={() => submitMutation.mutate()}
                      disabled={submitMutation.isPending}
                    >
                      <Flag size={16} />
                      {submitMutation.isPending ? "Envoi…" : "Terminer le quiz"}
                    </Button>
                  )}
                </div>
              </>
            ) : (
              <p className="text-secondary">Chargement des questions…</p>
            )}
          </Card>
        </div>
      )}
    </div>
  );
}
