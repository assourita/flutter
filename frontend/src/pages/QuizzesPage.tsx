import { useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { ArrowRight, Clock3, Search, Target } from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Skeleton } from "@/components/ui/Skeleton";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

interface Quiz {
  id: number;
  title: string;
  description: string;
  questions_count: number;
  passing_score: number;
  duration_minutes?: number;
  lesson?: number;
}

type DurationFilter = "all" | "short" | "medium" | "long";

export function QuizzesPage() {
  const { openMobileNav } = usePageChrome();
  const [search, setSearch] = useState("");
  const [duration, setDuration] = useState<DurationFilter>("all");

  const query = useQuery({
    queryKey: ["quizzes"],
    queryFn: async () => {
      const { data } = await api.get<Quiz[] | { results: Quiz[] }>("/quizzes/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  const filtered = useMemo(() => {
    const items = query.data || [];
    const q = search.trim().toLowerCase();
    return items.filter((item) => {
      const mins = item.duration_minutes ?? 0;
      if (duration === "short" && mins > 12) return false;
      if (duration === "medium" && (mins <= 12 || mins > 20)) return false;
      if (duration === "long" && mins <= 20) return false;
      if (!q) return true;
      return (
        item.title.toLowerCase().includes(q) ||
        (item.description || "").toLowerCase().includes(q)
      );
    });
  }, [duration, query.data, search]);

  const counts = useMemo(() => {
    const items = query.data || [];
    return {
      all: items.length,
      short: items.filter((i) => (i.duration_minutes ?? 0) <= 12).length,
      medium: items.filter((i) => {
        const m = i.duration_minutes ?? 0;
        return m > 12 && m <= 20;
      }).length,
      long: items.filter((i) => (i.duration_minutes ?? 0) > 20).length,
      questions: items.reduce((sum, i) => sum + (i.questions_count || 0), 0),
    };
  }, [query.data]);

  return (
    <div className="animate-fade-up flex h-[calc(100vh-2.5rem)] flex-col gap-4 overflow-hidden">
      <AppHeader
        title="Quiz"
        subtitle="Valide ta compréhension leçon par leçon"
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
                placeholder="Titre, thème…"
                className="w-full bg-transparent text-sm outline-none"
              />
            </label>
            <div className="mt-3 grid grid-cols-2 gap-2 text-center">
              <div className="rounded-xl bg-background px-2 py-2">
                <div className="text-lg font-semibold">{counts.all}</div>
                <div className="text-[11px] text-secondary">Quiz</div>
              </div>
              <div className="rounded-xl bg-background px-2 py-2">
                <div className="text-lg font-semibold">{counts.questions}</div>
                <div className="text-[11px] text-secondary">Questions</div>
              </div>
            </div>
          </Card>

          <Card className="flex min-h-0 flex-1 flex-col overflow-hidden p-4">
            <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Durée
            </div>
            <div className="mt-3 space-y-1.5">
              {(
                [
                  ["all", "Tous", counts.all],
                  ["short", "≤ 12 min", counts.short],
                  ["medium", "13–20 min", counts.medium],
                  ["long", "> 20 min", counts.long],
                ] as const
              ).map(([id, label, count]) => (
                <button
                  key={id}
                  type="button"
                  onClick={() => setDuration(id)}
                  className={cn(
                    "flex w-full items-center justify-between rounded-xl px-3 py-2 text-left text-sm transition",
                    duration === id
                      ? "bg-primary text-white"
                      : "text-secondary hover:bg-background hover:text-text",
                  )}
                >
                  <span>{label}</span>
                  <span className={cn("text-xs", duration === id ? "text-white/80" : "text-secondary")}>
                    {count}
                  </span>
                </button>
              ))}
            </div>
          </Card>
        </aside>

        <Card className="flex min-h-0 flex-col overflow-hidden p-4">
          <div className="flex shrink-0 items-center justify-between border-b border-border pb-3">
            <div>
              <div className="text-sm font-semibold">{filtered.length} quiz</div>
              <p className="mt-0.5 text-xs text-secondary">
                QCM, vrai/faux, prédiction et détection d’erreurs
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
                title="Aucun quiz"
                description="Modifie les filtres ou relance le seed du curriculum."
              />
            </div>
          ) : null}

          {!query.isLoading && filtered.length > 0 ? (
            <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
              {filtered.map((quiz) => (
                <Link
                  key={quiz.id}
                  to={`/quizzes/${quiz.id}`}
                  className="group flex items-start gap-3 rounded-2xl border border-border bg-background px-4 py-3 transition hover:border-primary hover:bg-primary-soft/40"
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <Badge tone="primary">{quiz.questions_count} questions</Badge>
                      <Badge tone="neutral">
                        <span className="inline-flex items-center gap-1">
                          <Target size={11} />
                          Seuil {quiz.passing_score}%
                        </span>
                      </Badge>
                      {quiz.duration_minutes ? (
                        <Badge tone="warning">
                          <span className="inline-flex items-center gap-1">
                            <Clock3 size={11} />
                            {quiz.duration_minutes} min
                          </span>
                        </Badge>
                      ) : null}
                    </div>
                    <h3 className="mt-2 text-sm font-semibold group-hover:text-primary">
                      {quiz.title}
                    </h3>
                    <p className="mt-1 line-clamp-2 text-sm leading-5 text-secondary">
                      {quiz.description}
                    </p>
                  </div>
                  <div className="mt-1 flex shrink-0 items-center gap-1 text-xs font-medium text-primary opacity-70 transition group-hover:opacity-100">
                    Commencer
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
