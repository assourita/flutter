import { useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { ArrowRight, Search } from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Skeleton } from "@/components/ui/Skeleton";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

interface Exercise {
  id: number;
  title: string;
  lesson_title: string;
  difficulty: string;
  statement: string;
  is_guided: boolean;
  exercise_type: string;
  objective?: string;
}

const difficultyLabel: Record<string, string> = {
  beginner: "Débutant",
  intermediate: "Intermédiaire",
  advanced: "Avancé",
  exam: "Examen",
};

const difficultyTone: Record<string, "success" | "primary" | "warning" | "error" | "neutral"> = {
  beginner: "success",
  intermediate: "primary",
  advanced: "warning",
  exam: "error",
};

const typeLabel: Record<string, string> = {
  complete: "Compléter",
  fix: "Corriger",
  find_bug: "Trouver le bug",
  predict: "Prédire",
  write_function: "Fonction",
  write_class: "Classe",
  collection: "Collection",
  build: "Construire",
  analyze: "Analyser",
};

type DifficultyFilter = "all" | "beginner" | "intermediate" | "advanced" | "exam";
type ModeFilter = "all" | "guided" | "solo";

export function ExercisesPage() {
  const { openMobileNav } = usePageChrome();
  const [difficulty, setDifficulty] = useState<DifficultyFilter>("all");
  const [mode, setMode] = useState<ModeFilter>("all");
  const [search, setSearch] = useState("");

  const query = useQuery({
    queryKey: ["exercises"],
    queryFn: async () => {
      const { data } = await api.get<Exercise[] | { results: Exercise[] }>("/exercises/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  const filtered = useMemo(() => {
    const items = query.data || [];
    const q = search.trim().toLowerCase();
    return items.filter((item) => {
      if (difficulty !== "all" && item.difficulty !== difficulty) return false;
      if (mode === "guided" && !item.is_guided) return false;
      if (mode === "solo" && item.is_guided) return false;
      if (!q) return true;
      return (
        item.title.toLowerCase().includes(q) ||
        item.lesson_title.toLowerCase().includes(q) ||
        item.statement.toLowerCase().includes(q)
      );
    });
  }, [difficulty, mode, query.data, search]);

  const counts = useMemo(() => {
    const items = query.data || [];
    return {
      all: items.length,
      beginner: items.filter((i) => i.difficulty === "beginner").length,
      intermediate: items.filter((i) => i.difficulty === "intermediate").length,
      advanced: items.filter((i) => i.difficulty === "advanced").length,
      exam: items.filter((i) => i.difficulty === "exam").length,
      guided: items.filter((i) => i.is_guided).length,
      solo: items.filter((i) => !i.is_guided).length,
    };
  }, [query.data]);

  return (
    <div className="animate-fade-up flex h-[calc(100vh-2.5rem)] flex-col gap-4 overflow-hidden">
      <AppHeader
        title="Exercices"
        subtitle="Énonce · code · correction automatique"
        onMenuClick={openMobileNav}
      />

      <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[240px_minmax(0,1fr)]">
        <aside className="flex min-h-0 flex-col gap-3 overflow-hidden">
          <Card className="shrink-0 p-4">
            <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
              Recherche
            </div>
            <label className="mt-3 flex items-center gap-2 rounded-xl border border-border bg-background px-3 py-2">
              <Search size={15} className="shrink-0 text-secondary" />
              <input
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Titre, leçon…"
                className="w-full bg-transparent text-sm outline-none"
              />
            </label>
          </Card>

          <Card className="flex min-h-0 flex-1 flex-col overflow-hidden p-4">
            <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Niveau
            </div>
            <div className="mt-3 space-y-1.5">
              {(
                [
                  ["all", "Tous", counts.all],
                  ["beginner", "Débutant", counts.beginner],
                  ["intermediate", "Intermédiaire", counts.intermediate],
                  ["advanced", "Avancé", counts.advanced],
                  ["exam", "Examen", counts.exam],
                ] as const
              ).map(([id, label, count]) => (
                <button
                  key={id}
                  type="button"
                  onClick={() => setDifficulty(id)}
                  className={cn(
                    "flex w-full items-center justify-between rounded-xl px-3 py-2 text-left text-sm transition",
                    difficulty === id
                      ? "bg-primary text-white"
                      : "text-secondary hover:bg-background hover:text-text",
                  )}
                >
                  <span>{label}</span>
                  <span className={cn("text-xs", difficulty === id ? "text-white/80" : "text-secondary")}>
                    {count}
                  </span>
                </button>
              ))}
            </div>

            <div className="mt-5 shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Mode
            </div>
            <div className="mt-3 space-y-1.5">
              {(
                [
                  ["all", "Tous", counts.all],
                  ["guided", "Guidé", counts.guided],
                  ["solo", "Autonome", counts.solo],
                ] as const
              ).map(([id, label, count]) => (
                <button
                  key={id}
                  type="button"
                  onClick={() => setMode(id)}
                  className={cn(
                    "flex w-full items-center justify-between rounded-xl px-3 py-2 text-left text-sm transition",
                    mode === id
                      ? "bg-primary-soft text-primary"
                      : "text-secondary hover:bg-background hover:text-text",
                  )}
                >
                  <span>{label}</span>
                  <span className="text-xs text-secondary">{count}</span>
                </button>
              ))}
            </div>
          </Card>
        </aside>

        <Card className="flex min-h-0 flex-col overflow-hidden p-4">
          <div className="flex shrink-0 items-center justify-between border-b border-border pb-3">
            <div>
              <div className="text-sm font-semibold">
                {filtered.length} exercice{filtered.length > 1 ? "s" : ""}
              </div>
              <p className="mt-0.5 text-xs text-secondary">
                Clique pour ouvrir l’éditeur et la correction
              </p>
            </div>
          </div>

          {query.isLoading ? (
            <div className="mt-4 space-y-3">
              <Skeleton className="h-24" />
              <Skeleton className="h-24" />
              <Skeleton className="h-24" />
            </div>
          ) : null}

          {!query.isLoading && filtered.length === 0 ? (
            <div className="flex flex-1 items-center justify-center">
              <EmptyState
                title="Aucun exercice"
                description="Modifie les filtres ou relance le seed du curriculum."
              />
            </div>
          ) : null}

          {!query.isLoading && filtered.length > 0 ? (
            <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
              {filtered.map((exercise) => (
                <Link
                  key={exercise.id}
                  to={`/exercises/${exercise.id}`}
                  className="group flex items-start gap-3 rounded-2xl border border-border bg-background px-4 py-3 transition hover:border-primary hover:bg-primary-soft/40"
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <Badge tone={difficultyTone[exercise.difficulty] || "neutral"}>
                        {difficultyLabel[exercise.difficulty] || exercise.difficulty}
                      </Badge>
                      <Badge tone="neutral">
                        {typeLabel[exercise.exercise_type] || exercise.exercise_type}
                      </Badge>
                      {exercise.is_guided ? (
                        <Badge tone="warning">Guidé</Badge>
                      ) : (
                        <Badge tone="neutral">Autonome</Badge>
                      )}
                    </div>
                    <h3 className="mt-2 text-sm font-semibold text-text group-hover:text-primary">
                      {exercise.title}
                    </h3>
                    <p className="mt-1 text-xs text-secondary">{exercise.lesson_title}</p>
                    <p className="mt-2 line-clamp-2 text-sm leading-5 text-secondary">
                      {exercise.statement}
                    </p>
                  </div>
                  <div className="mt-1 flex shrink-0 items-center gap-1 text-xs font-medium text-primary opacity-70 transition group-hover:opacity-100">
                    Ouvrir
                    <ArrowRight size={14} />
                  </div>
                </Link>
              ))}
            </div>
          ) : null}
        </Card>
      </div>
    </div>
  );
}
