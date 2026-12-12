import Editor from "@monaco-editor/react";
import { useMutation, useQuery } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  ArrowLeft,
  CheckCircle2,
  Eye,
  Lightbulb,
  RotateCcw,
  Send,
  XCircle,
} from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Skeleton } from "@/components/ui/Skeleton";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

type TestResult = {
  id?: string;
  label: string;
  passed: boolean;
};

type ResultTab = "tests" | "feedback" | "correction";

type ExerciseDetail = {
  id: number;
  title: string;
  lesson: number;
  lesson_title: string;
  statement: string;
  objective?: string;
  instructions?: string;
  example?: string;
  constraints?: string;
  expected_behavior?: string;
  starter_code?: string;
  difficulty?: string;
  exercise_type?: string;
  is_guided?: boolean;
  hints?: string[];
};

const difficultyLabel: Record<string, string> = {
  beginner: "Débutant",
  intermediate: "Intermédiaire",
  advanced: "Avancé",
  exam: "Examen",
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

const DEFAULT_STARTER = "void main() {\n  // ton code ici\n}\n";

export function ExerciseDetailPage() {
  const { exerciseId } = useParams();
  const { openMobileNav } = usePageChrome();
  const [code, setCode] = useState(DEFAULT_STARTER);
  const [feedback, setFeedback] = useState("");
  const [hint, setHint] = useState("");
  const [tests, setTests] = useState<TestResult[]>([]);
  const [score, setScore] = useState<number | null>(null);
  const [passed, setPassed] = useState(false);
  const [correction, setCorrection] = useState("");
  const [activeTab, setActiveTab] = useState<ResultTab>("tests");
  const [hintsOpen, setHintsOpen] = useState(false);
  const [visibleHints, setVisibleHints] = useState(0);

  const query = useQuery({
    queryKey: ["exercise", exerciseId],
    queryFn: async () => {
      const { data } = await api.get<ExerciseDetail>(`/exercises/${exerciseId}/`);
      return data;
    },
    enabled: Boolean(exerciseId),
  });

  useEffect(() => {
    if (query.data?.starter_code) {
      setCode(query.data.starter_code);
    }
    setFeedback("");
    setHint("");
    setTests([]);
    setScore(null);
    setPassed(false);
    setCorrection("");
    setActiveTab("tests");
    setHintsOpen(false);
    setVisibleHints(0);
  }, [query.data?.id, query.data?.starter_code]);

  const submitMutation = useMutation({
    mutationFn: async (reveal: boolean) => {
      const { data } = await api.post(`/exercises/${exerciseId}/submit/`, { code, reveal });
      return data;
    },
    onSuccess: (data, reveal) => {
      setFeedback(data.feedback || "Tentative enregistrée.");
      setHint(data.hint || "");
      setTests(data.tests || data.result?.tests || []);
      setScore(data.score ?? null);
      setPassed(Boolean(data.passed));
      setCorrection(data.correction || "");
      if (reveal && data.correction) {
        setActiveTab("correction");
      } else if ((data.tests || data.result?.tests || []).length > 0) {
        setActiveTab("tests");
      } else {
        setActiveTab("feedback");
      }
    },
  });

  function resetStarter() {
    setCode(query.data?.starter_code || DEFAULT_STARTER);
    setFeedback("");
    setHint("");
    setTests([]);
    setScore(null);
    setPassed(false);
    setCorrection("");
    setActiveTab("tests");
  }

  function revealNextHint() {
    const total = query.data?.hints?.length ?? 0;
    if (!total) return;
    setHintsOpen(true);
    setVisibleHints((n) => Math.min(total, n + 1));
  }

  const busy = submitMutation.isPending;
  const hints = query.data?.hints || [];

  return (
    <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
      <AppHeader
        title={query.data?.title || "Exercice"}
        subtitle={query.data?.lesson_title}
        onMenuClick={openMobileNav}
      />

      {query.isLoading ? (
        <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[320px_minmax(0,1fr)]">
          <Skeleton className="h-full" />
          <Skeleton className="h-full" />
        </div>
      ) : null}

      {!query.isLoading && query.data ? (
        <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[320px_minmax(0,1fr)]">
          <aside className="min-h-0 lg:flex lg:flex-col lg:gap-3 lg:overflow-hidden">
            <Card className="flex max-h-[40vh] flex-col overflow-hidden p-3 sm:p-4 lg:max-h-none lg:min-h-0 lg:flex-1">
              <div className="flex shrink-0 flex-wrap items-center gap-2">
                <Link
                  to="/exercises"
                  className="inline-flex items-center gap-1 text-xs font-medium text-secondary hover:text-primary"
                >
                  <ArrowLeft size={14} />
                  Liste
                </Link>
                <div className="mx-1 h-4 w-px bg-border" />
                <Badge>
                  {difficultyLabel[query.data.difficulty || ""] || query.data.difficulty}
                </Badge>
                {query.data.exercise_type ? (
                  <Badge tone="neutral">
                    {typeLabel[query.data.exercise_type] || query.data.exercise_type}
                  </Badge>
                ) : null}
                {query.data.is_guided ? <Badge tone="warning">Guidé</Badge> : null}
              </div>

              <div className="mt-4 min-h-0 flex-1 space-y-4 overflow-y-auto pr-1">
                <section>
                  <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                    Énoncé
                  </div>
                  <p className="mt-2 text-sm leading-6 text-text">{query.data.statement}</p>
                </section>

                {query.data.objective ? (
                  <section>
                    <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                      Objectif
                    </div>
                    <p className="mt-2 text-sm leading-6 text-secondary">{query.data.objective}</p>
                  </section>
                ) : null}

                {query.data.instructions ? (
                  <section>
                    <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                      Consignes
                    </div>
                    <p className="mt-2 text-sm leading-6 text-secondary">{query.data.instructions}</p>
                  </section>
                ) : null}

                {query.data.example ? (
                  <section className="rounded-xl bg-background px-3 py-2.5">
                    <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                      Exemple
                    </div>
                    <p className="mt-1.5 font-mono text-sm text-text">{query.data.example}</p>
                  </section>
                ) : null}

                {query.data.constraints ? (
                  <section>
                    <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                      Contraintes
                    </div>
                    <p className="mt-2 text-sm leading-6 text-secondary">{query.data.constraints}</p>
                  </section>
                ) : null}

                {query.data.expected_behavior ? (
                  <section>
                    <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                      Comportement attendu
                    </div>
                    <p className="mt-2 text-sm leading-6 text-secondary">
                      {query.data.expected_behavior}
                    </p>
                  </section>
                ) : null}

                {hints.length > 0 ? (
                  <section className="rounded-xl border border-border px-3 py-3">
                    <div className="flex items-center justify-between gap-2">
                      <div className="flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wide text-secondary">
                        <Lightbulb size={13} />
                        Indices
                      </div>
                      <Button
                        size="sm"
                        variant="soft"
                        onClick={revealNextHint}
                        disabled={visibleHints >= hints.length}
                      >
                        {visibleHints === 0
                          ? "Afficher"
                          : visibleHints >= hints.length
                            ? "Tous vus"
                            : "Suivant"}
                      </Button>
                    </div>
                    {hintsOpen && visibleHints > 0 ? (
                      <ul className="mt-3 space-y-2">
                        {hints.slice(0, visibleHints).map((item) => (
                          <li
                            key={item}
                            className="rounded-lg bg-[#FFF6E5] px-3 py-2 text-sm text-[#8A5A10]"
                          >
                            {item}
                          </li>
                        ))}
                      </ul>
                    ) : (
                      <p className="mt-2 text-xs text-secondary">
                        {hints.length} indice{hints.length > 1 ? "s" : ""} disponible
                        {hints.length > 1 ? "s" : ""} — révèle-les un par un.
                      </p>
                    )}
                  </section>
                ) : null}
              </div>

              <div className="mt-3 shrink-0 border-t border-border pt-3">
                <Link
                  to="/code-lab"
                  className="text-xs font-medium text-primary hover:underline"
                >
                  Ouvrir aussi dans le Code Lab →
                </Link>
              </div>
            </Card>
          </aside>

          <Card className="flex min-h-0 flex-col overflow-hidden p-3 sm:p-4">
            <div className="flex shrink-0 flex-wrap items-center gap-2 border-b border-border pb-3">
              <Button onClick={() => submitMutation.mutate(false)} disabled={busy} className="flex-1 sm:flex-none">
                <Send size={16} />
                {busy ? "Correction…" : "Soumettre"}
              </Button>
              <Button
                variant="secondary"
                onClick={() => submitMutation.mutate(true)}
                disabled={busy}
                size="sm"
              >
                <Eye size={16} />
                <span className="hidden sm:inline">Correction</span>
              </Button>
              <Button variant="secondary" onClick={resetStarter} disabled={busy} size="sm" className="hidden sm:inline-flex">
                <RotateCcw size={16} />
                Reset
              </Button>
              {score !== null ? (
                <Badge tone={passed ? "success" : "warning"} className="ml-auto">
                  {passed ? (
                    <span className="inline-flex items-center gap-1">
                      <CheckCircle2 size={12} /> {score}%
                    </span>
                  ) : (
                    <span className="inline-flex items-center gap-1">
                      <XCircle size={12} /> {score}%
                    </span>
                  )}
                </Badge>
              ) : (
                <Badge tone="neutral" className="ml-auto hidden sm:inline-flex">
                  Prêt
                </Badge>
              )}
            </div>

            <div className="mt-3 h-[38vh] min-h-[200px] overflow-hidden rounded-2xl border border-border lg:h-auto lg:min-h-0 lg:flex-1">
              <Editor
                height="100%"
                defaultLanguage="dart"
                theme="vs-dark"
                value={code}
                onChange={(value) => setCode(value || "")}
                options={{
                  fontFamily: "JetBrains Mono, Menlo, monospace",
                  fontSize: 13,
                  minimap: { enabled: false },
                  automaticLayout: true,
                  tabSize: 2,
                  scrollBeyondLastLine: false,
                  padding: { top: 12 },
                  wordWrap: "on",
                }}
              />
            </div>

            <div className="mt-3 flex shrink-0 flex-col overflow-hidden rounded-2xl border border-border">
              <div className="flex gap-1 border-b border-border bg-background px-2 py-1.5">
                {(
                  [
                    ["tests", "Tests"],
                    ["feedback", "Feedback"],
                    ["correction", "Correction"],
                  ] as const
                ).map(([id, label]) => (
                  <button
                    key={id}
                    type="button"
                    onClick={() => setActiveTab(id)}
                    className={cn(
                      "rounded-lg px-3 py-1.5 text-xs font-medium",
                      activeTab === id
                        ? "bg-primary text-white"
                        : "text-secondary hover:bg-surface hover:text-text",
                    )}
                  >
                    {label}
                    {id === "tests" && tests.length > 0 ? ` (${tests.filter((t) => t.passed).length}/${tests.length})` : ""}
                  </button>
                ))}
              </div>

              <div className="max-h-44 overflow-y-auto bg-[#111827] p-3 text-sm lg:max-h-48">
                {activeTab === "tests" ? (
                  tests.length === 0 ? (
                    <p className="font-mono text-[#9CA3AF]">
                      Soumets ton code pour lancer les tests automatiques.
                    </p>
                  ) : (
                    <div className="space-y-2">
                      {tests.map((test) => (
                        <div
                          key={`${test.id}-${test.label}`}
                          className="flex items-center justify-between gap-3 rounded-lg border border-[#374151] bg-[#1F2937] px-3 py-2"
                        >
                          <span className="text-[#E5E7EB]">{test.label}</span>
                          <Badge tone={test.passed ? "success" : "error"}>
                            {test.passed ? "OK" : "KO"}
                          </Badge>
                        </div>
                      ))}
                    </div>
                  )
                ) : null}

                {activeTab === "feedback" ? (
                  <div className="space-y-2 text-[#E5E7EB]">
                    <pre className="whitespace-pre-wrap font-sans text-sm leading-6">
                      {feedback || "Le feedback apparaîtra après une soumission."}
                    </pre>
                    {hint ? (
                      <div className="rounded-lg bg-[#1E3A5F] px-3 py-2 text-xs text-[#BFDBFE]">
                        Indice : {hint}
                      </div>
                    ) : null}
                  </div>
                ) : null}

                {activeTab === "correction" ? (
                  <pre className="whitespace-pre-wrap font-mono text-sm leading-6 text-[#D1FAE5]">
                    {correction ||
                      'Clique sur "Voir la correction" pour afficher la solution.'}
                  </pre>
                ) : null}
              </div>
            </div>
          </Card>
        </div>
      ) : null}
    </div>
  );
}
