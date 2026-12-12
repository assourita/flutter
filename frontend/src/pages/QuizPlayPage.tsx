import { useMutation, useQuery } from "@tanstack/react-query";
import { useMemo, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

export function QuizPlayPage() {
  const { quizId } = useParams();
  const { openMobileNav } = usePageChrome();
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, unknown>>({});
  const [result, setResult] = useState<any>(null);

  const query = useQuery({
    queryKey: ["quiz", quizId],
    queryFn: async () => {
      const { data } = await api.get(`/quizzes/${quizId}/`);
      return data;
    },
    enabled: Boolean(quizId),
  });

  const questions = query.data?.questions || [];
  const current = questions[index];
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
    return (
      <div className="animate-fade-up">
        <AppHeader title="Résultats du quiz" onMenuClick={openMobileNav} />
        <Card>
          <div className="text-3xl font-semibold">{result.percentage}%</div>
          <p className="mt-2 text-sm text-secondary">
            Score {result.score}/{result.max_score}
          </p>
          <div className="mt-5 space-y-3">
            {(result.details || []).map((item: any) => (
              <div key={item.question_id} className="rounded-2xl border border-border px-4 py-3">
                <div className="flex items-center justify-between gap-3">
                  <Badge tone={item.correct ? "success" : "error"}>
                    {item.correct ? "Correct" : "Incorrect"}
                  </Badge>
                </div>
                <p className="mt-2 text-sm text-secondary">{item.explanation}</p>
              </div>
            ))}
          </div>
          <div className="mt-6 flex flex-wrap gap-3">
            <Link to="/quizzes" className="text-sm text-primary">
              Retour aux quiz
            </Link>
            <Link to="/teacher" className="text-sm text-primary">
              Réviser avec le professeur
            </Link>
          </div>
        </Card>
      </div>
    );
  }

  return (
    <div className="animate-fade-up">
      <AppHeader
        title={query.data?.title || "Quiz"}
        subtitle={`Question ${Math.min(index + 1, questions.length || 1)} / ${questions.length || 0}`}
        onMenuClick={openMobileNav}
      />
      <Card>
        <ProgressBar value={progress} />
        {current ? (
          <>
            <h2 className="mt-5 text-xl font-semibold">{current.statement}</h2>
            <div className="mt-6 space-y-2">
              {(current.options || []).map((option: any) => {
                const selected = answers[String(current.id)] === option.value;
                return (
                  <button
                    key={String(option.value)}
                    type="button"
                    className={cn(
                      "block w-full rounded-xl border px-4 py-3 text-left text-sm transition",
                      selected ? "border-primary bg-primary-soft" : "border-border hover:border-primary",
                    )}
                    onClick={() =>
                      setAnswers((prev) => ({ ...prev, [String(current.id)]: option.value }))
                    }
                  >
                    {option.label}
                  </button>
                );
              })}
            </div>
            <div className="mt-6 flex gap-3">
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
                  Terminer
                </Button>
              )}
            </div>
          </>
        ) : (
          <p className="mt-4 text-secondary">Chargement des questions...</p>
        )}
      </Card>
    </div>
  );
}
