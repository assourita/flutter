import { useMutation, useQuery } from "@tanstack/react-query";
import { useEffect, useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  ArrowLeft,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Clock3,
  Flag,
  Play,
  XCircle,
} from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { Skeleton } from "@/components/ui/Skeleton";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

type ExamQuestion = {
  id: string;
  type: string;
  points: number;
  statement: string;
  options?: Array<{ value: string | boolean; label: string }>;
  skill?: string;
};

type ExamResultDetail = {
  id: string;
  correct: boolean;
  earned: number;
  points: number;
  skill?: string;
  statement?: string;
  explanation?: string;
};

const typeLabel: Record<string, string> = {
  mcq: "QCM",
  true_false: "Vrai / Faux",
  predict: "Prédiction",
  find_error: "Trouver l’erreur",
  short: "Réponse courte",
};

export function ExamPlayPage() {
  const { examId } = useParams();
  const { openMobileNav } = usePageChrome();
  const [attemptId, setAttemptId] = useState<number | null>(null);
  const [questions, setQuestions] = useState<ExamQuestion[]>([]);
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, unknown>>({});
  const [secondsLeft, setSecondsLeft] = useState<number | null>(null);
  const [result, setResult] = useState<any>(null);
  const [meta, setMeta] = useState<{
    title: string;
    duration_minutes: number;
    total_score: number;
  } | null>(null);

  const examQuery = useQuery({
    queryKey: ["exam", examId],
    queryFn: async () => {
      const { data } = await api.get(`/exams/${examId}/`);
      return data;
    },
    enabled: Boolean(examId),
  });

  const startMutation = useMutation({
    mutationFn: async () => {
      const { data } = await api.post(`/exams/${examId}/start/`);
      return data;
    },
    onSuccess: (data) => {
      setAttemptId(data.id);
      setQuestions(data.exam?.questions || []);
      setMeta({
        title: data.exam?.title || examQuery.data?.title,
        duration_minutes: data.exam?.duration_minutes || examQuery.data?.duration_minutes || 45,
        total_score: data.exam?.total_score || examQuery.data?.total_score || 20,
      });
      setSecondsLeft((data.exam?.duration_minutes || examQuery.data?.duration_minutes || 45) * 60);
      setIndex(0);
      setAnswers({});
      setResult(null);
    },
  });

  const submitMutation = useMutation({
    mutationFn: async () => {
      const { data } = await api.post(`/exams/${examId}/submit/`, {
        attempt_id: attemptId,
        answers,
      });
      return data;
    },
    onSuccess: setResult,
  });

  useEffect(() => {
    if (secondsLeft === null || result || !attemptId) return;
    if (secondsLeft <= 0) {
      void submitMutation.mutateAsync();
      return;
    }
    const timer = window.setTimeout(
      () => setSecondsLeft((value) => (value == null ? value : value - 1)),
      1000,
    );
    return () => window.clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [secondsLeft, result, attemptId]);

  const current = questions[index];
  const answeredCount = useMemo(
    () => questions.filter((q) => answers[q.id] !== undefined && String(answers[q.id]).trim() !== "").length,
    [answers, questions],
  );
  const progress = useMemo(
    () => (questions.length ? Math.round(((index + 1) / questions.length) * 100) : 0),
    [index, questions.length],
  );
  const mm = secondsLeft != null ? Math.floor(secondsLeft / 60) : 0;
  const ss = secondsLeft != null ? secondsLeft % 60 : 0;
  const urgent = secondsLeft != null && secondsLeft <= 5 * 60;

  if (result) {
    const details: ExamResultDetail[] =
      result.details || result.analysis?.details || [];
    const mastered: string[] = result.analysis?.mastered_skills || [];
    const toReview: string[] = result.analysis?.skills_to_review || [];

    return (
      <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
        <AppHeader title="Résultats de l’examen" onMenuClick={openMobileNav} />

        <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[280px_minmax(0,1fr)]">
          <Card className="flex min-h-0 flex-col overflow-hidden p-4">
            <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
              Note
            </div>
            <div className="mt-3 text-4xl font-semibold">{result.percentage}%</div>
            <p className="mt-2 text-sm text-secondary">
              {result.score}/{result.max_score || meta?.total_score}
            </p>
            <ProgressBar
              className="mt-4"
              value={result.percentage || 0}
              barClassName={(result.percentage || 0) >= 70 ? "bg-success" : undefined}
            />
            {result.analysis?.summary ? (
              <p className="mt-4 text-sm leading-6 text-secondary">{result.analysis.summary}</p>
            ) : null}

            {mastered.length > 0 ? (
              <div className="mt-4">
                <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                  Maîtrisé
                </div>
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {mastered.map((skill) => (
                    <Badge key={skill} tone="success">
                      {skill}
                    </Badge>
                  ))}
                </div>
              </div>
            ) : null}

            {toReview.length > 0 ? (
              <div className="mt-4">
                <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                  À revoir
                </div>
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {toReview.map((skill) => (
                    <Badge key={skill} tone="warning">
                      {skill}
                    </Badge>
                  ))}
                </div>
              </div>
            ) : null}

            <div className="mt-auto space-y-2 border-t border-border pt-4">
              <Link to="/exams" className="block text-sm font-medium text-primary">
                ← Retour aux examens
              </Link>
              <Link to="/teacher" className="block text-sm font-medium text-primary">
                Réviser les lacunes →
              </Link>
            </div>
          </Card>

          <Card className="flex min-h-0 flex-col overflow-hidden p-4">
            <div className="shrink-0 border-b border-border pb-3 text-sm font-semibold">
              Correction détaillée
            </div>
            <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
              {details.map((item, i) => (
                <div
                  key={item.id || `${i}`}
                  className="rounded-2xl border border-border bg-background px-4 py-3"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="text-xs text-secondary">Q{i + 1}</span>
                      {item.skill ? <Badge tone="neutral">{item.skill}</Badge> : null}
                    </div>
                    <Badge tone={item.correct ? "success" : "error"}>
                      <span className="inline-flex items-center gap-1">
                        {item.correct ? <CheckCircle2 size={12} /> : <XCircle size={12} />}
                        {item.earned}/{item.points}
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

  if (!attemptId) {
    return (
      <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
        <AppHeader
          title={examQuery.data?.title || "Examen blanc"}
          subtitle="Briefing avant démarrage"
          onMenuClick={openMobileNav}
        />

        {examQuery.isLoading ? (
          <Skeleton className="min-h-0 flex-1" />
        ) : (
          <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[300px_minmax(0,1fr)]">
            <Card className="flex min-h-0 flex-col overflow-hidden p-4">
              <Link
                to="/exams"
                className="inline-flex items-center gap-1 text-xs font-medium text-secondary hover:text-primary"
              >
                <ArrowLeft size={14} />
                Liste des examens
              </Link>

              <div className="mt-4 space-y-3">
                <div className="rounded-xl bg-background px-3 py-3">
                  <div className="flex items-center gap-2 text-xs uppercase tracking-wide text-secondary">
                    <Clock3 size={13} />
                    Durée
                  </div>
                  <div className="mt-1 text-lg font-semibold">
                    {examQuery.data?.duration_minutes} min
                  </div>
                </div>
                <div className="grid grid-cols-2 gap-2">
                  <div className="rounded-xl bg-background px-3 py-3">
                    <div className="text-xs text-secondary">Questions</div>
                    <div className="mt-1 text-lg font-semibold">
                      {examQuery.data?.questions_count}
                    </div>
                  </div>
                  <div className="rounded-xl bg-background px-3 py-3">
                    <div className="text-xs text-secondary">Barème</div>
                    <div className="mt-1 text-lg font-semibold">
                      /{examQuery.data?.total_score}
                    </div>
                  </div>
                </div>
              </div>

              <Button
                className="mt-auto"
                onClick={() => startMutation.mutate()}
                disabled={startMutation.isPending}
              >
                <Play size={16} />
                {startMutation.isPending ? "Démarrage…" : "Démarrer l’épreuve"}
              </Button>
            </Card>

            <Card className="flex min-h-0 flex-col overflow-hidden p-4">
              <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                Consignes
              </div>
              <p className="mt-3 text-sm leading-6 text-secondary">
                {examQuery.data?.description}
              </p>

              <div className="mt-5 text-xs font-semibold uppercase tracking-wide text-secondary">
                Compétences couvertes
              </div>
              <div className="mt-3 flex flex-wrap gap-2">
                {(examQuery.data?.skills || []).map((skill: string) => (
                  <Badge key={skill}>{skill}</Badge>
                ))}
              </div>

              {(examQuery.data?.preview_questions || []).length > 0 ? (
                <>
                  <div className="mt-5 text-xs font-semibold uppercase tracking-wide text-secondary">
                    Aperçu des questions
                  </div>
                  <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
                    {examQuery.data.preview_questions.map((q: any, i: number) => (
                      <div
                        key={q.id || i}
                        className="rounded-xl border border-border bg-background px-3 py-2.5"
                      >
                        <div className="flex flex-wrap items-center gap-2">
                          <span className="text-xs text-secondary">Q{i + 1}</span>
                          <Badge tone="neutral">{typeLabel[q.type] || q.type}</Badge>
                          <Badge tone="primary">{q.points} pt</Badge>
                          {q.skill ? <Badge tone="warning">{q.skill}</Badge> : null}
                        </div>
                        <p className="mt-1.5 line-clamp-2 text-sm text-text">{q.statement}</p>
                      </div>
                    ))}
                  </div>
                </>
              ) : null}
            </Card>
          </div>
        )}
      </div>
    );
  }

  return (
    <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
      <AppHeader
        title={meta?.title || "Examen en cours"}
        subtitle={`${answeredCount}/${questions.length} répondues`}
        onMenuClick={openMobileNav}
      />

      <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[220px_minmax(0,1fr)]">
        <div className="space-y-2 lg:hidden">
          <div
            className={cn(
              "rounded-xl px-3 py-2 text-center",
              urgent ? "bg-[#FDECEC] text-error" : "bg-surface text-text border border-border",
            )}
          >
            <div className="text-[11px] font-semibold uppercase tracking-wide opacity-70">
              Temps restant
            </div>
            <div className="font-mono text-xl font-semibold tabular-nums">
              {mm}:{String(ss).padStart(2, "0")}
            </div>
          </div>
          <ProgressBar value={progress} />
          <div className="flex gap-1.5 overflow-x-auto pb-1">
            {questions.map((q, i) => {
              const answered =
                answers[q.id] !== undefined && String(answers[q.id]).trim() !== "";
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
            <div
              className={cn(
                "rounded-xl px-3 py-3 text-center",
                urgent ? "bg-[#FDECEC] text-error" : "bg-background text-text",
              )}
            >
              <div className="text-[11px] font-semibold uppercase tracking-wide opacity-70">
                Temps restant
              </div>
              <div className="mt-1 font-mono text-2xl font-semibold tabular-nums">
                {mm}:{String(ss).padStart(2, "0")}
              </div>
            </div>
            <div className="mt-3 text-xs text-secondary">
              Question {index + 1}/{questions.length}
            </div>
            <ProgressBar className="mt-2" value={progress} />
          </Card>

          <Card className="flex min-h-0 flex-1 flex-col overflow-hidden p-4">
            <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Navigation
            </div>
            <div className="mt-3 grid min-h-0 flex-1 grid-cols-5 content-start gap-1.5 overflow-y-auto pr-1">
              {questions.map((q, i) => {
                const answered =
                  answers[q.id] !== undefined && String(answers[q.id]).trim() !== "";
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
              disabled={submitMutation.isPending}
            >
              <Flag size={15} />
              {submitMutation.isPending ? "Envoi…" : "Soumettre"}
            </Button>
          </Card>
        </aside>

        <Card className="flex min-h-0 flex-col overflow-hidden p-4">
          {current ? (
            <>
              <div className="flex shrink-0 flex-wrap items-center gap-2 border-b border-border pb-3">
                <Badge tone="neutral">{typeLabel[current.type] || current.type}</Badge>
                <Badge tone="primary">{current.points || 1} pt</Badge>
                {current.skill ? <Badge tone="warning">{current.skill}</Badge> : null}
                {answers[current.id] !== undefined &&
                String(answers[current.id]).trim() !== "" ? (
                  <Badge tone="success" className="ml-auto">
                    Répondu
                  </Badge>
                ) : (
                  <Badge tone="neutral" className="ml-auto">
                    En attente
                  </Badge>
                )}
              </div>

              <div className="mt-4 min-h-0 flex-1 overflow-y-auto pr-1">
                <h2 className="text-lg font-semibold leading-7">{current.statement}</h2>

                {current.type === "short" ? (
                  <textarea
                    className="mt-5 min-h-32 w-full rounded-xl border border-border bg-background px-3 py-2 text-sm outline-none ring-primary focus:ring-2"
                    placeholder="Ta réponse…"
                    value={String(answers[current.id] ?? "")}
                    onChange={(e) =>
                      setAnswers((prev) => ({ ...prev, [current.id]: e.target.value }))
                    }
                  />
                ) : (
                  <div className="mt-5 space-y-2">
                    {(current.options || []).map((option) => {
                      const selected = answers[current.id] === option.value;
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
                            setAnswers((prev) => ({ ...prev, [current.id]: option.value }))
                          }
                        >
                          {option.label}
                        </button>
                      );
                    })}
                  </div>
                )}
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
                    {submitMutation.isPending ? "Envoi…" : "Soumettre l’examen"}
                  </Button>
                )}
              </div>
            </>
          ) : null}
        </Card>
      </div>
    </div>
  );
}
