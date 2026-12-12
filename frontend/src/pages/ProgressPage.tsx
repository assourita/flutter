import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { DonutChart } from "@/components/ui/DonutChart";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { Skeleton } from "@/components/ui/Skeleton";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import type { ProgressStatistics } from "@/types";

export function ProgressPage() {
  const { openMobileNav } = usePageChrome();

  const statsQuery = useQuery({
    queryKey: ["progress-statistics"],
    queryFn: async () => {
      const { data } = await api.get<ProgressStatistics>("/progress/statistics/");
      return data;
    },
  });

  const analyticsQuery = useQuery({
    queryKey: ["analytics-summary"],
    queryFn: async () => {
      const { data } = await api.get("/analytics/summary/");
      return data;
    },
  });

  const stats = statsQuery.data;
  const analytics = analyticsQuery.data;

  if (statsQuery.isLoading) {
    return (
      <div className="animate-fade-up">
        <AppHeader title="Progression" onMenuClick={openMobileNav} />
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {Array.from({ length: 4 }).map((_, i) => (
            <Skeleton key={i} className="h-28" />
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Progression"
        subtitle="Suivi réel de ton apprentissage"
        onMenuClick={openMobileNav}
      />

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <Card>
          <div className="text-sm text-secondary">Progression globale</div>
          <div className="mt-2 text-3xl font-semibold">{stats?.completion_rate ?? 0}%</div>
        </Card>
        <Card>
          <div className="text-sm text-secondary">Leçons terminées</div>
          <div className="mt-2 text-3xl font-semibold">{stats?.completed_lessons ?? 0}</div>
        </Card>
        <Card>
          <div className="text-sm text-secondary">Quiz réalisés</div>
          <div className="mt-2 text-3xl font-semibold">{analytics?.quiz_attempts ?? 0}</div>
        </Card>
        <Card>
          <div className="text-sm text-secondary">Score moyen quiz</div>
          <div className="mt-2 text-3xl font-semibold">{analytics?.average_quiz_score ?? 0}%</div>
        </Card>
      </div>

      <div className="mt-5 grid gap-4 xl:grid-cols-[280px_minmax(0,1fr)]">
        <Card>
          <h3 className="font-semibold">Répartition</h3>
          <div className="mt-4">
            <DonutChart
              mastered={stats?.completed_lessons ?? 0}
              inProgress={stats?.in_progress_lessons ?? 0}
              toReview={stats?.to_review_lessons ?? 0}
            />
          </div>
        </Card>

        <Card>
          <div className="mb-4 flex items-center justify-between">
            <h3 className="font-semibold">Progression par module</h3>
            <Badge>Examen {stats?.exam_date}</Badge>
          </div>
          <div className="space-y-4">
            {(stats?.module_progress ?? []).map((module) => (
              <div key={module.id}>
                <div className="mb-2 flex items-center justify-between gap-3">
                  <div>
                    <div className="text-sm font-medium">
                      Module {module.order}. {module.title}
                    </div>
                    <div className="text-xs text-secondary">
                      {module.lessons_completed}/{module.lessons_total} leçons
                    </div>
                  </div>
                  <Link to={`/courses/1/modules/${module.id}`} className="text-xs text-primary">
                    Ouvrir
                  </Link>
                </div>
                <ProgressBar value={module.percent} />
              </div>
            ))}
          </div>
        </Card>
      </div>
    </div>
  );
}
