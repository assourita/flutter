import { useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Skeleton } from "@/components/ui/Skeleton";
import { api } from "@/services/api";

interface Exercise {
  id: number;
  title: string;
  lesson_title: string;
  difficulty: string;
  statement: string;
  is_guided: boolean;
  exercise_type: string;
}

const difficultyLabel: Record<string, string> = {
  beginner: "Débutant",
  intermediate: "Intermédiaire",
  advanced: "Avancé",
  exam: "Examen",
};

export function ExercisesPage() {
  const { openMobileNav } = usePageChrome();
  const [filter, setFilter] = useState("all");

  const query = useQuery({
    queryKey: ["exercises"],
    queryFn: async () => {
      const { data } = await api.get<Exercise[] | { results: Exercise[] }>("/exercises/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  const filtered = useMemo(() => {
    const items = query.data || [];
    if (filter === "all") return items;
    return items.filter((item) => item.difficulty === filter);
  }, [filter, query.data]);

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Exercices"
        subtitle="Entraîne-toi avec correction automatique des critères clés"
        onMenuClick={openMobileNav}
      />

      <div className="mb-4 flex flex-wrap gap-2">
        {[
          ["all", "Tous"],
          ["beginner", "Débutant"],
          ["intermediate", "Intermédiaire"],
          ["exam", "Examen"],
        ].map(([id, label]) => (
          <button
            key={id}
            type="button"
            onClick={() => setFilter(id)}
            className={
              filter === id
                ? "rounded-full bg-primary px-3 py-1.5 text-sm text-white"
                : "rounded-full border border-border bg-surface px-3 py-1.5 text-sm text-secondary"
            }
          >
            {label}
          </button>
        ))}
      </div>

      {query.isLoading ? (
        <div className="grid gap-4 md:grid-cols-2">
          <Skeleton className="h-40" />
          <Skeleton className="h-40" />
        </div>
      ) : null}

      {!query.isLoading && filtered.length === 0 ? (
        <EmptyState
          title="Aucun exercice"
          description="Relance le seed du curriculum pour charger les exercices d'examen."
        />
      ) : (
        <div className="grid gap-4 md:grid-cols-2">
          {filtered.map((exercise) => (
            <Card key={exercise.id} className="flex flex-col">
              <div className="flex flex-wrap gap-2">
                <Badge>{difficultyLabel[exercise.difficulty] || exercise.difficulty}</Badge>
                {exercise.is_guided ? <Badge tone="warning">Guidé</Badge> : <Badge tone="neutral">Autonome</Badge>}
              </div>
              <h3 className="mt-3 font-semibold">{exercise.title}</h3>
              <p className="mt-1 text-xs text-secondary">{exercise.lesson_title}</p>
              <p className="mt-3 line-clamp-3 text-sm leading-6 text-secondary">{exercise.statement}</p>
              <Link
                to={`/exercises/${exercise.id}`}
                className="mt-auto pt-4 text-sm font-medium text-primary"
              >
                Ouvrir l'exercice
              </Link>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
