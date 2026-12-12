import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { BookOpen } from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { EmptyState } from "@/components/ui/EmptyState";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { Skeleton } from "@/components/ui/Skeleton";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import type { ProgressStatistics } from "@/types";

const levelLabel: Record<string, string> = {
  beginner: "Débutant",
  intermediate: "Intermédiaire",
  advanced: "Avancé",
  exam: "Examen",
};

export function CoursesPage() {
  const { openMobileNav } = usePageChrome();

  const statsQuery = useQuery({
    queryKey: ["progress-statistics"],
    queryFn: async () => {
      const { data } = await api.get<ProgressStatistics>("/progress/statistics/");
      return data;
    },
  });

  const modules = statsQuery.data?.module_progress ?? [];

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Mes cours"
        subtitle="Les 15 modules du parcours Dart & Flutter"
        onMenuClick={openMobileNav}
      />

      {statsQuery.isLoading ? (
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {Array.from({ length: 6 }).map((_, index) => (
            <Skeleton key={index} className="h-48" />
          ))}
        </div>
      ) : null}

      {!statsQuery.isLoading && modules.length === 0 ? (
        <EmptyState
          title="Aucun module disponible"
          description="Le programme pédagogique n'a pas encore été chargé."
        />
      ) : null}

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {modules.map((module) => (
          <Link key={module.id} to={`/courses/1/modules/${module.id}`}>
            <Card className="h-full transition hover:-translate-y-0.5 hover:shadow-md">
              <div className="flex items-start justify-between gap-3">
                <div className="rounded-2xl bg-primary-soft p-3 text-primary">
                  <BookOpen size={20} />
                </div>
                <Badge>Module {module.order}</Badge>
              </div>
              <h3 className="mt-4 text-lg font-semibold">{module.title}</h3>
              <p className="mt-2 text-sm text-secondary">
                Niveau {levelLabel[module.level] || module.level}
              </p>
              <div className="mt-5">
                <div className="mb-2 flex justify-between text-xs text-secondary">
                  <span>
                    {module.lessons_completed}/{module.lessons_total} leçons
                  </span>
                  <span>{module.percent}%</span>
                </div>
                <ProgressBar value={module.percent} />
              </div>
            </Card>
          </Link>
        ))}
      </div>
    </div>
  );
}
