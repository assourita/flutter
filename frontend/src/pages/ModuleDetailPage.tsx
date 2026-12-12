import { useQuery } from "@tanstack/react-query";
import { Link, useParams } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Card } from "@/components/ui/Card";
import { Skeleton } from "@/components/ui/Skeleton";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import type { Module } from "@/types";

export function ModuleDetailPage() {
  const { moduleId } = useParams();
  const { openMobileNav } = usePageChrome();
  const moduleQuery = useQuery({
    queryKey: ["module", moduleId],
    queryFn: async () => {
      const { data } = await api.get<Module>(`/modules/${moduleId}/`);
      return data;
    },
    enabled: Boolean(moduleId),
  });

  const module = moduleQuery.data;

  return (
    <div className="animate-fade-up">
      <AppHeader
        title={module?.title || "Module"}
        subtitle={module?.description || "Détail du module"}
        onMenuClick={openMobileNav}
      />
      {moduleQuery.isLoading ? (
        <div className="space-y-3">
          <Skeleton className="h-24" />
          <Skeleton className="h-24" />
        </div>
      ) : null}
      <div className="space-y-3">
        {module?.lessons.map((lesson) => (
          <Card key={lesson.id} className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <div className="flex items-center gap-2">
                <Badge>Leçon {lesson.order}</Badge>
                <span className="text-xs text-secondary">{lesson.estimated_duration_minutes} min</span>
              </div>
              <h3 className="mt-2 font-semibold">{lesson.title}</h3>
              <p className="mt-1 text-sm text-secondary">{lesson.summary}</p>
            </div>
            <Link
              to={`/learn/${lesson.id}`}
              className="rounded-xl bg-primary px-4 py-2 text-sm font-medium text-white"
            >
              Ouvrir
            </Link>
          </Card>
        ))}
      </div>
    </div>
  );
}
