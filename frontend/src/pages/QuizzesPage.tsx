import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Skeleton } from "@/components/ui/Skeleton";
import { api } from "@/services/api";

interface Quiz {
  id: number;
  title: string;
  description: string;
  questions_count: number;
  passing_score: number;
  duration_minutes?: number;
}

export function QuizzesPage() {
  const { openMobileNav } = usePageChrome();
  const query = useQuery({
    queryKey: ["quizzes"],
    queryFn: async () => {
      const { data } = await api.get<Quiz[] | { results: Quiz[] }>("/quizzes/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Quiz"
        subtitle="Valide ta compréhension leçon par leçon"
        onMenuClick={openMobileNav}
      />

      {query.isLoading ? (
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          <Skeleton className="h-36" />
          <Skeleton className="h-36" />
          <Skeleton className="h-36" />
        </div>
      ) : null}

      {!query.isLoading && (query.data?.length ?? 0) === 0 ? (
        <EmptyState
          title="Aucun quiz"
          description="Les quiz seront disponibles après le seed du curriculum."
        />
      ) : (
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {query.data?.map((quiz) => (
            <Card key={quiz.id}>
              <Badge tone="primary">{quiz.questions_count} question(s)</Badge>
              <h3 className="mt-3 font-semibold">{quiz.title}</h3>
              <p className="mt-2 text-sm leading-6 text-secondary">{quiz.description}</p>
              <p className="mt-3 text-xs text-secondary">
                Seuil de réussite : {quiz.passing_score}%
                {quiz.duration_minutes ? ` · ${quiz.duration_minutes} min` : ""}
              </p>
              <Link to={`/quizzes/${quiz.id}`} className="mt-4 inline-block text-sm font-medium text-primary">
                Commencer
              </Link>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
