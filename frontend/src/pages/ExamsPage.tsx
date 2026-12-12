import { useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { ArrowRight, Clock3, Search } from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { usePageChrome } from "@/hooks/usePageChrome";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { Skeleton } from "@/components/ui/Skeleton";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

type Exam = {
  id: number;
  title: string;
  description: string;
  duration_minutes: number;
  total_score: number;
  skills: string[];
  questions_count: number;
};

type Attempt = {
  id: number;
  exam_title?: string;
  percentage?: number;
  score?: number;
  created_at?: string;
};

export function ExamsPage() {
  const { openMobileNav } = usePageChrome();
  const [search, setSearch] = useState("");
  const [selectedSkill, setSelectedSkill] = useState<string>("all");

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
      const { data } = await api.get<Attempt[] | { results: Attempt[] }>("/exams/attempts/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  const skills = useMemo(() => {
    const set = new Set<string>();
    (query.data || []).forEach((exam) => (exam.skills || []).forEach((s) => set.add(s)));
    return Array.from(set).sort((a, b) => a.localeCompare(b, "fr"));
  }, [query.data]);

  const filtered = useMemo(() => {
    const items = query.data || [];
    const q = search.trim().toLowerCase();
    return items.filter((exam) => {
      if (selectedSkill !== "all" && !(exam.skills || []).includes(selectedSkill)) return false;
      if (!q) return true;
      return (
        exam.title.toLowerCase().includes(q) ||
        (exam.description || "").toLowerCase().includes(q) ||
        (exam.skills || []).some((s) => s.toLowerCase().includes(q))
      );
    });
  }, [query.data, search, selectedSkill]);

  return (
    <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
      <AppHeader
        title="Examens blancs"
        subtitle="Simule les conditions de l’épreuve du 14 décembre"
        onMenuClick={openMobileNav}
      />

      <label className="flex items-center gap-2 rounded-xl border border-border bg-surface px-3 py-2.5 lg:hidden">
        <Search size={16} className="shrink-0 text-secondary" />
        <input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Rechercher un examen…"
          className="w-full bg-transparent text-sm outline-none"
        />
      </label>

      <div className="flex gap-2 overflow-x-auto pb-1 lg:hidden">
        <button
          type="button"
          onClick={() => setSelectedSkill("all")}
          className={cn(
            "shrink-0 rounded-full px-3 py-1.5 text-sm",
            selectedSkill === "all" ? "bg-primary text-white" : "border border-border bg-surface text-secondary",
          )}
        >
          Tous
        </button>
        {skills.slice(0, 8).map((skill) => (
          <button
            key={skill}
            type="button"
            onClick={() => setSelectedSkill(skill)}
            className={cn(
              "shrink-0 rounded-full px-3 py-1.5 text-sm",
              selectedSkill === skill
                ? "bg-primary text-white"
                : "border border-border bg-surface text-secondary",
            )}
          >
            {skill}
          </button>
        ))}
      </div>

      <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[260px_minmax(0,1fr)]">
        <aside className="hidden min-h-0 flex-col gap-3 overflow-hidden lg:flex">
          <Card className="shrink-0 p-4">
            <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
              Recherche
            </div>
            <label className="mt-3 flex items-center gap-2 rounded-xl border border-border bg-background px-3 py-2">
              <Search size={15} className="shrink-0 text-secondary" />
              <input
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Titre, compétence…"
                className="w-full bg-transparent text-sm outline-none"
              />
            </label>
          </Card>

          <Card className="flex max-h-[42%] min-h-0 flex-col overflow-hidden p-4">
            <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Compétences
            </div>
            <div className="mt-3 min-h-0 flex-1 space-y-1 overflow-y-auto pr-1">
              <button
                type="button"
                onClick={() => setSelectedSkill("all")}
                className={cn(
                  "flex w-full items-center justify-between rounded-xl px-3 py-2 text-left text-sm",
                  selectedSkill === "all"
                    ? "bg-primary text-white"
                    : "text-secondary hover:bg-background hover:text-text",
                )}
              >
                Toutes
                <span className="text-xs opacity-80">{query.data?.length ?? 0}</span>
              </button>
              {skills.map((skill) => (
                <button
                  key={skill}
                  type="button"
                  onClick={() => setSelectedSkill(skill)}
                  className={cn(
                    "w-full truncate rounded-xl px-3 py-2 text-left text-sm",
                    selectedSkill === skill
                      ? "bg-primary-soft text-primary"
                      : "text-secondary hover:bg-background hover:text-text",
                  )}
                >
                  {skill}
                </button>
              ))}
            </div>
          </Card>

          <Card className="flex min-h-0 flex-1 flex-col overflow-hidden p-4">
            <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Tentatives récentes
            </div>
            <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
              {(attemptsQuery.data?.length ?? 0) === 0 ? (
                <p className="text-xs text-secondary">Aucune tentative pour l’instant.</p>
              ) : (
                attemptsQuery.data?.map((attempt) => (
                  <div
                    key={attempt.id}
                    className="rounded-xl border border-border bg-background px-3 py-2"
                  >
                    <div className="truncate text-sm font-medium">
                      {attempt.exam_title || `Tentative #${attempt.id}`}
                    </div>
                    <div className="mt-1.5 flex items-center justify-between gap-2">
                      <Badge tone={(attempt.percentage || 0) >= 70 ? "success" : "warning"}>
                        {attempt.percentage ?? 0}%
                      </Badge>
                      {attempt.created_at ? (
                        <span className="text-[11px] text-secondary">
                          {new Date(attempt.created_at).toLocaleDateString("fr-FR")}
                        </span>
                      ) : null}
                    </div>
                  </div>
                ))
              )}
            </div>
          </Card>
        </aside>

        <Card className="flex min-h-0 flex-col overflow-hidden p-4">
          <div className="flex shrink-0 items-center justify-between border-b border-border pb-3">
            <div>
              <div className="text-sm font-semibold">
                {filtered.length} examen{filtered.length > 1 ? "s" : ""}
              </div>
              <p className="mt-0.5 text-xs text-secondary">
                Chronométrés · barème · analyse des compétences
              </p>
            </div>
          </div>

          {query.isLoading ? (
            <div className="mt-4 space-y-3">
              <Skeleton className="h-32" />
              <Skeleton className="h-32" />
            </div>
          ) : null}

          {!query.isLoading && filtered.length === 0 ? (
            <div className="flex flex-1 items-center justify-center">
              <EmptyState
                title="Aucun examen blanc"
                description="Modifie les filtres ou lance le seed du curriculum."
              />
            </div>
          ) : null}

          {!query.isLoading && filtered.length > 0 ? (
            <div className="mt-3 min-h-0 flex-1 space-y-3 overflow-y-auto pr-1">
              {filtered.map((exam) => (
                <Link
                  key={exam.id}
                  to={`/exams/${exam.id}`}
                  className="group block rounded-2xl border border-border bg-background px-4 py-4 transition hover:border-primary hover:bg-primary-soft/40"
                >
                  <div className="flex flex-wrap items-start justify-between gap-3">
                    <div className="min-w-0 flex-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <Badge tone="warning">
                          <span className="inline-flex items-center gap-1">
                            <Clock3 size={11} />
                            {exam.duration_minutes} min
                          </span>
                        </Badge>
                        <Badge tone="primary">{exam.questions_count} questions</Badge>
                        <Badge tone="neutral">/{exam.total_score}</Badge>
                      </div>
                      <h3 className="mt-2 text-base font-semibold group-hover:text-primary">
                        {exam.title}
                      </h3>
                      <p className="mt-1.5 line-clamp-2 text-sm leading-6 text-secondary">
                        {exam.description}
                      </p>
                      <div className="mt-3 flex flex-wrap gap-1.5">
                        {(exam.skills || []).slice(0, 6).map((skill) => (
                          <Badge key={skill} tone="neutral">
                            {skill}
                          </Badge>
                        ))}
                        {(exam.skills || []).length > 6 ? (
                          <Badge tone="neutral">+{exam.skills.length - 6}</Badge>
                        ) : null}
                      </div>
                    </div>
                    <div className="flex shrink-0 items-center gap-1 text-xs font-medium text-primary opacity-70 transition group-hover:opacity-100">
                      Commencer
                      <ArrowRight size={14} />
                    </div>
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
