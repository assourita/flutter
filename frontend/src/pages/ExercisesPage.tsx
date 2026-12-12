import { useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { ArrowRight, Search } from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import {
  FilterChip,
  MobileFilterBar,
  PageShell,
  PageSplit,
} from "@/components/layout/PageShell";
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

  const sidebar = (
    <>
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
    </>
  );

  return (
    <PageShell>
      <AppHeader
        title="Exercices"
        subtitle="Énonce · code · correction automatique"
        onMenuClick={openMobileNav}
      />

      <label className="flex items-center gap-2 rounded-xl border border-border bg-surface px-3 py-2.5 lg:hidden">
        <Search size={16} className="shrink-0 text-secondary" />
        <input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Rechercher un exercice…"
          className="w-full bg-transparent text-sm outline-none"
        />
      </label>

      <MobileFilterBar>
        {(
          [
            ["all", "Tous"],
            ["beginner", "Débutant"],
            ["intermediate", "Intermédiaire"],
            ["exam", "Examen"],
          ] as const
        ).map(([id, label]) => (
          <FilterChip key={id} active={difficulty === id} onClick={() => setDifficulty(id)}>
            {label}
          </FilterChip>
        ))}
        <FilterChip active={mode === "guided"} onClick={() => setMode(mode === "guided" ? "all" : "guided")}>
          Guidé
        </FilterChip>
      </MobileFilterBar>

      <PageSplit sidebar={sidebar}>
        <Card className="flex min-h-0 flex-col p-3 sm:p-4 lg:overflow-hidden">
          <div className="mb-3 shrink-0 text-sm font-semibold">
            {filtered.length} exercice{filtered.length > 1 ? "s" : ""}
          </div>

          {query.isLoading ? (
            <div className="space-y-3">
              <Skeleton className="h-24" />
              <Skeleton className="h-24" />
            </div>
          ) : null}

          {!query.isLoading && filtered.length === 0 ? (
            <EmptyState
              title="Aucun exercice"
              description="Modifie les filtres ou relance le seed du curriculum."
            />
          ) : null}

          {!query.isLoading && filtered.length > 0 ? (
            <div className="space-y-2 lg:min-h-0 lg:flex-1 lg:overflow-y-auto lg:pr-1">
              {filtered.map((exercise) => (
                <Link
                  key={exercise.id}
                  to={`/exercises/${exercise.id}`}
                  className="group flex items-start gap-3 rounded-2xl border border-border bg-background px-3 py-3 transition hover:border-primary active:bg-primary-soft/40 sm:px-4"
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex flex-wrap items-center gap-1.5">
                      <Badge tone={difficultyTone[exercise.difficulty] || "neutral"}>
                        {difficultyLabel[exercise.difficulty] || exercise.difficulty}
                      </Badge>
                      <Badge tone="neutral">
                        {typeLabel[exercise.exercise_type] || exercise.exercise_type}
                      </Badge>
                    </div>
                    <h3 className="mt-2 text-sm font-semibold group-hover:text-primary">
                      {exercise.title}
                    </h3>
                    <p className="mt-1 text-xs text-secondary">{exercise.lesson_title}</p>
                    <p className="mt-2 line-clamp-2 text-sm leading-5 text-secondary">
                      {exercise.statement}
                    </p>
                  </div>
                  <ArrowRight size={16} className="mt-1 shrink-0 text-primary opacity-60" />
                </Link>
              ))}
            </div>
          ) : null}
        </Card>
      </PageSplit>
    </PageShell>
  );
}
