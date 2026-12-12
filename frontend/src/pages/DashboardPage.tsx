import { useMutation, useQuery } from "@tanstack/react-query";
import { useMemo, useState, type FormEvent } from "react";
import { Link } from "react-router-dom";
import {
  BookOpen,
  Brain,
  CheckCircle2,
  Code2,
  Layers3,
  Send,
  Sparkles,
  Target,
  Trophy,
} from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { DonutChart } from "@/components/ui/DonutChart";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { Skeleton } from "@/components/ui/Skeleton";
import { useAuth } from "@/features/auth/AuthContext";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import type { ProgressStatistics } from "@/types";
import { cn } from "@/utils/cn";

const levelLabel: Record<string, string> = {
  beginner: "Débutant",
  intermediate: "Intermédiaire",
  advanced: "Avancé",
  exam: "Examen",
};

const moduleIcons = [BookOpen, Layers3, Code2, Brain, Sparkles, Trophy];

export function DashboardPage() {
  const { user } = useAuth();
  const { openMobileNav } = usePageChrome();
  const [chatInput, setChatInput] = useState("");
  const [quickReplies, setQuickReplies] = useState<string[]>([]);

  const statsQuery = useQuery({
    queryKey: ["progress-statistics"],
    queryFn: async () => {
      const { data } = await api.get<ProgressStatistics>("/progress/statistics/");
      return data;
    },
  });

  const chatMutation = useMutation({
    mutationFn: async (message: string) => {
      const { data } = await api.post<{ reply: string }>("/ai/chat/", {
        message,
        mode: "question",
        context: { title: "Dashboard professeur" },
      });
      return data.reply;
    },
    onSuccess: (reply) => {
      setQuickReplies((prev) => [...prev.slice(-2), reply]);
      setChatInput("");
    },
  });

  const stats = statsQuery.data;
  const resume = stats?.resume_lesson;
  const moduleProgress = stats?.module_progress ?? [];

  const donut = useMemo(() => {
    const mastered = stats?.completed_lessons ?? 0;
    const inProgress = stats?.in_progress_lessons ?? 0;
    const toReview = stats?.to_review_lessons ?? 0;
    const untouched = Math.max(
      (stats?.total_lessons ?? 0) - mastered - inProgress - toReview,
      0,
    );
    return {
      mastered,
      inProgress: inProgress + untouched,
      toReview,
    };
  }, [stats]);

  async function onQuickChat(event: FormEvent) {
    event.preventDefault();
    if (!chatInput.trim()) return;
    await chatMutation.mutateAsync(chatInput.trim());
  }

  function sendPreset(message: string) {
    void chatMutation.mutateAsync(message);
  }

  return (
    <div className="animate-fade-up">
      <AppHeader onMenuClick={openMobileNav} />

      {statsQuery.isLoading ? (
        <div className="grid gap-4 xl:grid-cols-[minmax(0,1.7fr)_340px]">
          <Skeleton className="h-52" />
          <Skeleton className="h-52" />
        </div>
      ) : (
        <div className="grid gap-5 xl:grid-cols-[minmax(0,1.7fr)_340px]">
          <div className="space-y-5">
            <Card className="relative overflow-hidden border-0 bg-gradient-to-br from-[#4F67E8] via-[#5266D5] to-[#3548A9] p-4 text-white shadow-[0_20px_40px_rgba(82,102,213,0.28)] sm:p-6">
              <div className="absolute -right-10 -top-10 h-40 w-40 rounded-full bg-white/10" />
              <div className="absolute right-16 -bottom-12 h-32 w-32 rounded-full bg-white/10" />
              <Badge className="bg-white/15 text-white">
                Module {resume?.module_order ?? 1} · {resume?.module_title ?? "Parcours Flutter"}
              </Badge>
              <h2 className="relative mt-4 max-w-2xl text-xl font-semibold leading-tight sm:text-3xl">
                {resume
                  ? `Leçon ${resume.order} : ${resume.title}`
                  : "Commence ton parcours Dart & Flutter"}
              </h2>
              <p className="relative mt-3 max-w-xl text-sm text-white/80">
                Objectif examen : {stats?.exam_date || "14 décembre 2026"}. Reprends exactement là où
                tu t'étais arrêté.
              </p>
              <div className="relative mt-6 flex flex-wrap items-center gap-4">
                <div className="min-w-[180px] flex-1">
                  <div className="mb-2 flex justify-between text-xs text-white/80">
                    <span>Progression du module</span>
                    <span>{resume?.percent ?? 0}%</span>
                  </div>
                  <ProgressBar
                    value={resume?.percent ?? 0}
                    className="bg-white/20"
                    barClassName="bg-white"
                  />
                </div>
                <Link to={resume ? `/learn/${resume.id}` : "/courses"}>
                  <Button className="bg-white text-primary hover:bg-[#F4F6FF]" size="lg">
                    Continuer le cours
                  </Button>
                </Link>
              </div>
            </Card>

            <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
              {[
                {
                  label: "Modules",
                  value: stats?.modules_count ?? moduleProgress.length,
                  icon: Layers3,
                  tone: "bg-[#EEF1FB] text-primary",
                },
                {
                  label: "Leçons terminées",
                  value: stats?.completed_lessons ?? 0,
                  icon: CheckCircle2,
                  tone: "bg-[#E8F8F1] text-success",
                },
                {
                  label: "Exercices réussis",
                  value: `${stats?.exercise_success_rate ?? 0}%`,
                  icon: Code2,
                  tone: "bg-[#FFF6E5] text-[#B57A1A]",
                },
                {
                  label: "Score moyen",
                  value: `${stats?.average_quiz_score ?? 0}%`,
                  icon: Trophy,
                  tone: "bg-[#F3EEFF] text-[#6B4DE6]",
                },
              ].map((item) => (
                <Card key={item.label} className="p-4">
                  <div className="flex items-center justify-between">
                    <div className={cn("rounded-xl p-2", item.tone)}>
                      <item.icon size={18} />
                    </div>
                  </div>
                  <div className="mt-4 text-2xl font-semibold text-text">{item.value}</div>
                  <div className="mt-1 text-sm text-secondary">{item.label}</div>
                </Card>
              ))}
            </div>

            <section>
              <div className="mb-4 flex items-center justify-between">
                <h3 className="text-lg font-semibold">Mon parcours</h3>
                <Link to="/courses" className="text-sm font-medium text-primary">
                  Voir tout
                </Link>
              </div>
              <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
                {moduleProgress.slice(0, 6).map((module, index) => {
                  const Icon = moduleIcons[index % moduleIcons.length];
                  const done = module.percent >= 100;
                  const started = module.percent > 0 && !done;
                  return (
                    <Card key={module.id} className="flex flex-col">
                      <div className="flex items-start justify-between gap-3">
                        <div className="rounded-2xl bg-primary-soft p-3 text-primary">
                          <Icon size={20} />
                        </div>
                        <Badge tone={done ? "success" : started ? "warning" : "neutral"}>
                          {levelLabel[module.level] || module.level}
                        </Badge>
                      </div>
                      <h4 className="mt-4 text-base font-semibold">{module.title}</h4>
                      <div className="mt-4">
                        <div className="mb-2 flex justify-between text-xs text-secondary">
                          <span>
                            {module.lessons_completed}/{module.lessons_total} leçons
                          </span>
                          <span>{module.percent}%</span>
                        </div>
                        <ProgressBar value={module.percent} />
                      </div>
                      <Link to={`/courses/1/modules/${module.id}`} className="mt-5">
                        <Button variant={done ? "soft" : "primary"} className="w-full">
                          {done ? "Réviser" : started ? "Continuer" : "Commencer"}
                        </Button>
                      </Link>
                    </Card>
                  );
                })}
              </div>
            </section>

            <div className="grid gap-4 lg:grid-cols-2">
              <Card>
                <h3 className="text-lg font-semibold">Activité récente</h3>
                <div className="mt-4 space-y-3">
                  {(stats?.recent_activity?.length ?? 0) === 0 ? (
                    <p className="text-sm text-secondary">
                      Aucune activité pour l'instant. Ouvre une leçon pour commencer.
                    </p>
                  ) : (
                    stats?.recent_activity?.map((item) => (
                      <div
                        key={item.id}
                        className="flex items-center justify-between gap-3 rounded-2xl bg-background px-3 py-3"
                      >
                        <div>
                          <div className="text-sm font-medium">{item.title}</div>
                          <div className="text-xs text-secondary">{item.module_title}</div>
                        </div>
                        <Badge
                          tone={
                            item.status === "completed"
                              ? "success"
                              : item.status === "to_review"
                                ? "warning"
                                : "primary"
                          }
                        >
                          {item.status === "completed"
                            ? "Terminé"
                            : item.status === "to_review"
                              ? "À revoir"
                              : "En cours"}
                        </Badge>
                      </div>
                    ))
                  )}
                </div>
              </Card>

              <Card className="relative overflow-hidden">
                <div className="absolute -right-6 -top-6 opacity-20">
                  <Target size={120} className="text-primary" />
                </div>
                <Badge>Personnalisé</Badge>
                <h3 className="mt-3 text-lg font-semibold">Recommandation du professeur</h3>
                <p className="mt-3 text-sm leading-6 text-secondary">
                  Concentre-toi d'abord sur les structures de contrôle et les fonctions. Ce sont les
                  bases les plus demandées à l'examen. Ensuite, enchaîne sur les widgets Flutter.
                </p>
                <Link to={resume ? `/learn/${resume.id}` : "/teacher"} className="mt-5 inline-block">
                  <Button>Revoir la leçon</Button>
                </Link>
              </Card>
            </div>
          </div>

          <div className="space-y-5">
            <Card className="flex min-h-[420px] flex-col">
              <div className="flex items-center gap-3">
                <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-primary text-white">
                  <Brain size={22} />
                </div>
                <div>
                  <div className="font-semibold">Mon professeur IA</div>
                  <div className="flex items-center gap-1.5 text-xs text-success">
                    <span className="h-2 w-2 rounded-full bg-success" />
                    En ligne
                  </div>
                </div>
              </div>

              <div className="mt-4 flex flex-wrap gap-2">
                {[
                  "Explique une notion",
                  "Corrige mon code",
                  "Interroge-moi",
                  "Propose un exercice",
                ].map((label) => (
                  <button
                    key={label}
                    type="button"
                    onClick={() => sendPreset(label)}
                    className="rounded-full border border-border bg-background px-3 py-1.5 text-xs text-secondary hover:border-primary hover:text-primary"
                  >
                    {label}
                  </button>
                ))}
              </div>

              <div className="mt-4 flex-1 space-y-3 overflow-y-auto">
                <div className="rounded-2xl bg-primary-soft px-3 py-3 text-sm leading-6 text-text">
                  Bonjour {user?.first_name || "toi"} ! Je suis là pour t'expliquer, t'interroger et
                  corriger ton code. Que veux-tu travailler maintenant ?
                </div>
                {quickReplies.map((reply, index) => (
                  <div
                    key={`${index}-${reply.slice(0, 12)}`}
                    className="rounded-2xl bg-background px-3 py-3 text-sm leading-6 text-secondary"
                  >
                    {reply}
                  </div>
                ))}
              </div>

              <form className="mt-4 flex gap-2" onSubmit={onQuickChat}>
                <input
                  className="flex-1 rounded-xl border border-border bg-background px-3 py-2.5 text-sm outline-none ring-primary focus:ring-2"
                  placeholder="Écrivez votre message..."
                  value={chatInput}
                  onChange={(e) => setChatInput(e.target.value)}
                />
                <Button type="submit" disabled={chatMutation.isPending} aria-label="Envoyer">
                  <Send size={16} />
                </Button>
              </form>
            </Card>

            <Card>
              <h3 className="text-lg font-semibold">Progression globale</h3>
              <div className="mt-5">
                <DonutChart
                  mastered={donut.mastered}
                  inProgress={donut.inProgress}
                  toReview={donut.toReview}
                />
              </div>
              <div className="mt-5 space-y-2 text-sm">
                <div className="flex items-center justify-between">
                  <span className="flex items-center gap-2 text-secondary">
                    <span className="h-2.5 w-2.5 rounded-full bg-primary" /> Maîtrisé
                  </span>
                  <span className="font-medium">{stats?.completed_lessons ?? 0}</span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="flex items-center gap-2 text-secondary">
                    <span className="h-2.5 w-2.5 rounded-full bg-[#8EA0F0]" /> En cours
                  </span>
                  <span className="font-medium">{stats?.in_progress_lessons ?? 0}</span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="flex items-center gap-2 text-secondary">
                    <span className="h-2.5 w-2.5 rounded-full bg-[#D7DDF5]" /> À revoir
                  </span>
                  <span className="font-medium">{stats?.to_review_lessons ?? 0}</span>
                </div>
              </div>
            </Card>
          </div>
        </div>
      )}
    </div>
  );
}
