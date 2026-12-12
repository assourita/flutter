import { useMutation, useQuery } from "@tanstack/react-query";
import { useEffect, useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { ProgressBar } from "@/components/ui/ProgressBar";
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

export function ExamPlayPage() {
  const { examId } = useParams();
  const { openMobileNav } = usePageChrome();
  const [attemptId, setAttemptId] = useState<number | null>(null);
  const [questions, setQuestions] = useState<ExamQuestion[]>([]);
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, unknown>>({});
  const [secondsLeft, setSecondsLeft] = useState<number | null>(null);
  const [result, setResult] = useState<any>(null);
  const [meta, setMeta] = useState<{ title: string; duration_minutes: number; total_score: number } | null>(
    null,
  );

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
  const progress = useMemo(
    () => (questions.length ? Math.round(((index + 1) / questions.length) * 100) : 0),
    [index, questions.length],
  );
  const mm = secondsLeft != null ? Math.floor(secondsLeft / 60) : 0;
  const ss = secondsLeft != null ? secondsLeft % 60 : 0;

  if (result) {
    return (
      <div className="animate-fade-up">
        <AppHeader title="Résultats de l'examen" onMenuClick={openMobileNav} />
        <Card>
          <div className="text-3xl font-semibold">{result.percentage}%</div>
          <p className="mt-2 text-sm text-secondary">
            Note {result.score}/{result.max_score || meta?.total_score}
          </p>
          <p className="mt-3 text-sm text-secondary">{result.analysis?.summary}</p>
          <div className="mt-4 flex flex-wrap gap-2">
            {(result.analysis?.mastered_skills || []).map((skill: string) => (
              <Badge key={skill} tone="success">
                Maîtrisé : {skill}
              </Badge>
            ))}
            {(result.analysis?.skills_to_review || []).map((skill: string) => (
              <Badge key={skill} tone="warning">
                À revoir : {skill}
              </Badge>
            ))}
          </div>
          <div className="mt-6 space-y-3">
            {(result.details || result.analysis?.details || []).map((item: any) => (
              <div key={item.id} className="rounded-2xl border border-border px-4 py-3">
                <div className="flex items-center justify-between gap-3">
                  <Badge tone={item.correct ? "success" : "error"}>
                    {item.correct ? "OK" : "KO"} · {item.earned}/{item.points}
                  </Badge>
                  <span className="text-xs text-secondary">{item.skill}</span>
                </div>
                <p className="mt-2 text-sm font-medium">{item.statement}</p>
                <p className="mt-1 text-sm text-secondary">{item.explanation}</p>
              </div>
            ))}
          </div>
          <div className="mt-6 flex flex-wrap gap-3">
            <Link to="/exams" className="text-sm text-primary">
              Retour aux examens
            </Link>
            <Link to="/teacher" className="text-sm text-primary">
              Réviser les lacunes
            </Link>
          </div>
        </Card>
      </div>
    );
  }

  if (!attemptId) {
    return (
      <div className="animate-fade-up">
        <AppHeader
          title={examQuery.data?.title || "Examen blanc"}
          subtitle="Préparation"
          onMenuClick={openMobileNav}
        />
        <Card>
          <p className="text-sm leading-6 text-secondary">{examQuery.data?.description}</p>
          <div className="mt-4 text-sm text-secondary">
            Durée : {examQuery.data?.duration_minutes} min · Barème : /{examQuery.data?.total_score} ·{" "}
            {examQuery.data?.questions_count} questions
          </div>
          <div className="mt-4 flex flex-wrap gap-2">
            {(examQuery.data?.skills || []).map((skill: string) => (
              <Badge key={skill}>{skill}</Badge>
            ))}
          </div>
          <Button className="mt-6" onClick={() => startMutation.mutate()} disabled={startMutation.isPending}>
            {startMutation.isPending ? "Démarrage..." : "Démarrer l'épreuve"}
          </Button>
        </Card>
      </div>
    );
  }

  return (
    <div className="animate-fade-up">
      <AppHeader
        title={meta?.title || "Examen en cours"}
        subtitle={`Temps restant ${mm}:${String(ss).padStart(2, "0")}`}
        onMenuClick={openMobileNav}
      />
      <Card>
        <div className="mb-2 flex items-center justify-between text-sm text-secondary">
          <span>
            Question {index + 1}/{questions.length}
          </span>
          <span>{current?.points || 1} pt(s)</span>
        </div>
        <ProgressBar value={progress} />
        {current ? (
          <>
            <h2 className="mt-5 text-xl font-semibold">{current.statement}</h2>
            {current.skill ? (
              <Badge className="mt-3" tone="neutral">
                {current.skill}
              </Badge>
            ) : null}

            {current.type === "short" ? (
              <textarea
                className="mt-5 min-h-28 w-full rounded-xl border border-border bg-background px-3 py-2 text-sm outline-none ring-primary focus:ring-2"
                placeholder="Ta réponse..."
                value={String(answers[current.id] ?? "")}
                onChange={(e) => setAnswers((prev) => ({ ...prev, [current.id]: e.target.value }))}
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
                        "block w-full rounded-xl border px-4 py-3 text-left text-sm",
                        selected ? "border-primary bg-primary-soft" : "border-border hover:border-primary",
                      )}
                      onClick={() => setAnswers((prev) => ({ ...prev, [current.id]: option.value }))}
                    >
                      {option.label}
                    </button>
                  );
                })}
              </div>
            )}

            <div className="mt-6 flex flex-wrap gap-3">
              <Button
                variant="secondary"
                disabled={index === 0}
                onClick={() => setIndex((value) => Math.max(0, value - 1))}
              >
                Précédent
              </Button>
              {index < questions.length - 1 ? (
                <Button onClick={() => setIndex((value) => value + 1)}>Suivant</Button>
              ) : (
                <Button onClick={() => submitMutation.mutate()} disabled={submitMutation.isPending}>
                  Soumettre l'examen
                </Button>
              )}
            </div>
          </>
        ) : null}
      </Card>
    </div>
  );
}
