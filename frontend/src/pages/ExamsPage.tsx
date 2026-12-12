import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Skeleton } from "@/components/ui/Skeleton";
import { api } from "@/services/api";

type Exam = {
  id: number;
  title: string;
  description: string;
  duration_minutes: number;
  total_score: number;
  skills: string[];
  questions_count: number;
};

export function ExamsPage() {
  const { openMobileNav } = usePageChrome();
  const query = useQuery({
    queryKey: ["exams"],
    queryFn: async () => {
      const { data } = await api.get<Exam[] | { results: Exam[] }>("/exams/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  const attemptsQuery = useQuery({
    queryKey: ["exam-attempts"],
    queryFn: async () => {
      const { data } = await api.get("/exams/attempts/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Examens blancs"
        subtitle="Simule les conditions de l'épreuve du 14 décembre"
        onMenuClick={openMobileNav}
      />

      {query.isLoading ? (
        <div className="grid gap-4 md:grid-cols-2">
          <Skeleton className="h-48" />
          <Skeleton className="h-48" />
        </div>
      ) : null}

      {!query.isLoading && (query.data?.length ?? 0) === 0 ? (
        <EmptyState
          title="Aucun examen blanc"
          description="Lance le seed du curriculum pour charger les examens de révision."
        />
      ) : (
        <div className="grid gap-4 md:grid-cols-2">
          {query.data?.map((exam) => (
            <Card key={exam.id}>
              <Badge tone="warning">{exam.duration_minutes} min</Badge>
              <h3 className="mt-3 text-lg font-semibold">{exam.title}</h3>
              <p className="mt-2 text-sm leading-6 text-secondary">{exam.description}</p>
              <p className="mt-3 text-xs text-secondary">
                {exam.questions_count} questions · /{exam.total_score}
              </p>
              <div className="mt-3 flex flex-wrap gap-2">
                {(exam.skills || []).slice(0, 4).map((skill) => (
                  <Badge key={skill} tone="neutral">
                    {skill}
                  </Badge>
                ))}
              </div>
              <Link
                to={`/exams/${exam.id}`}
                className="mt-5 inline-flex rounded-xl bg-primary px-4 py-2 text-sm font-medium text-white"
              >
                Commencer
              </Link>
            </Card>
          ))}
        </div>
      )}

      {(attemptsQuery.data?.length ?? 0) > 0 ? (
        <Card className="mt-5">
          <h3 className="font-semibold">Tentatives récentes</h3>
          <div className="mt-3 space-y-2">
            {attemptsQuery.data.map((attempt: any) => (
              <div
                key={attempt.id}
                className="flex flex-wrap items-center justify-between gap-2 rounded-xl bg-background px-3 py-2 text-sm"
              >
                <span>{attempt.exam_title}</span>
                <Badge tone={(attempt.percentage || 0) >= 70 ? "success" : "warning"}>
                  {attempt.percentage ?? 0}%
                </Badge>
              </div>
            ))}
          </div>
        </Card>
      ) : null}
    </div>
  );
}
