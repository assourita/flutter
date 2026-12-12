import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useMemo, useState, type FormEvent, type ReactNode } from "react";
import { Link, useParams } from "react-router-dom";
import {
  AlertTriangle,
  BookOpenCheck,
  CheckCircle2,
  Code2,
  Lightbulb,
  ClipboardList,
  HelpCircle,
  ListChecks,
  Menu,
  Sparkles,
} from "lucide-react";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { Skeleton } from "@/components/ui/Skeleton";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import type { Lesson } from "@/types";
import { cn } from "@/utils/cn";

type ExampleWalkthrough = { line: string; explanation: string };

type LessonExample = {
  title: string;
  code: string;
  commentary?: string;
  expected_output?: string;
  why?: string;
  walkthrough?: ExampleWalkthrough[];
};

type LessonContent = {
  introduction?: string;
  analogy?: string;
  definitions?: Array<{ term: string; definition: string }>;
  explanation?: string;
  examples?: LessonExample[];
  line_by_line?: ExampleWalkthrough[];
  common_errors?: string[];
  best_practices?: string[];
  summary?: string[];
  guided_exercise?: { title?: string; statement?: string };
  autonomous_exercise?: { title?: string; statement?: string };
  checkpoint_question?: string;
  exam_tips?: string[];
};

function Section({
  id,
  title,
  icon,
  children,
}: {
  id: string;
  title: string;
  icon?: ReactNode;
  children: ReactNode;
}) {
  return (
    <section id={id} className="scroll-mt-6 border-t border-border pt-6 first:border-t-0 first:pt-0">
      <h2 className="flex items-center gap-2 text-lg font-semibold text-text">
        {icon}
        {title}
      </h2>
      <div className="mt-3">{children}</div>
    </section>
  );
}

export function LessonPage() {
  const { lessonId } = useParams();
  const queryClient = useQueryClient();
  const { openMobileNav } = usePageChrome();
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState<Array<{ role: string; content: string }>>([]);
  const [teacherOpen, setTeacherOpen] = useState(false);
  const [quizAnswers, setQuizAnswers] = useState<Record<string, string | boolean>>({});
  const [quizResult, setQuizResult] = useState<{
    score: number;
    max_score: number;
    percentage: number;
    details?: Array<{ question_id: number; correct: boolean; explanation?: string }>;
  } | null>(null);
  const [quizIndex, setQuizIndex] = useState(0);

  const lessonQuery = useQuery({
    queryKey: ["lesson", lessonId],
    queryFn: async () => {
      const { data } = await api.get<Lesson>(`/lessons/${lessonId}/`);
      return data;
    },
    enabled: Boolean(lessonId),
  });

  const moduleLessonsQuery = useQuery({
    queryKey: ["module-lessons", lessonQuery.data?.module],
    queryFn: async () => {
      const { data } = await api.get<Lesson[] | { results: Lesson[] }>(
        `/lessons/?module=${lessonQuery.data?.module}`,
      );
      return Array.isArray(data) ? data : data.results;
    },
    enabled: Boolean(lessonQuery.data?.module),
  });

  const completeMutation = useMutation({
    mutationFn: async () => {
      await api.post(`/progress/lessons/${lessonId}/complete/`);
    },
    onSuccess: async () => {
      await queryClient.invalidateQueries({ queryKey: ["progress-statistics"] });
    },
  });

  const chatMutation = useMutation({
    mutationFn: async (text: string) => {
      const { data } = await api.post<{ reply: string; suggestions?: string[] }>("/ai/chat/", {
        message: text,
        mode: "teach",
        context: {
          lesson_id: Number(lessonId),
          lesson_title: lessonQuery.data?.title,
          module_title: lessonQuery.data?.module_title,
          title: `Leçon · ${lessonQuery.data?.title || ""}`,
        },
      });
      return data;
    },
    onSuccess: (data, text) => {
      setChat((prev) => [
        ...prev,
        { role: "user", content: text },
        { role: "assistant", content: data.reply },
      ]);
      setMessage("");
    },
  });

  const lesson = lessonQuery.data;
  const content = (lesson?.content || {}) as LessonContent;
  const moduleLessons = moduleLessonsQuery.data ?? [];

  const toc = useMemo(
    () => [
      { id: "objectives", label: "Objectifs" },
      { id: "intro", label: "Introduction" },
      { id: "definitions", label: "Définitions" },
      { id: "explanation", label: "Explication" },
      { id: "examples", label: "Exemples" },
      { id: "errors", label: "Erreurs" },
      { id: "practice", label: "Entraînement" },
      { id: "graded-exercises", label: "Exercices notés" },
      { id: "lesson-quiz", label: "Questions" },
      { id: "summary", label: "Résumé" },
    ],
    [],
  );

  useEffect(() => {
    setChat([]);
    setMessage("");
    setQuizAnswers({});
    setQuizResult(null);
    setQuizIndex(0);
  }, [lessonId]);

  const lessonQuiz = lessonQuery.data?.quizzes?.[0];
  const lessonExercises = lessonQuery.data?.exercises ?? [];
  const quizQuestions = lessonQuiz?.questions ?? [];
  const currentQuizQuestion = quizQuestions[quizIndex];

  const quizSubmitMutation = useMutation({
    mutationFn: async () => {
      if (!lessonQuiz) throw new Error("Aucun quiz");
      const { data } = await api.post(`/quizzes/${lessonQuiz.id}/submit/`, {
        answers: quizAnswers,
      });
      return data;
    },
    onSuccess: (data) => setQuizResult(data),
  });

  async function onAsk(event: FormEvent) {
    event.preventDefault();
    if (!message.trim()) return;
    await chatMutation.mutateAsync(message.trim());
  }

  function askPreset(text: string) {
    void chatMutation.mutateAsync(text);
    setTeacherOpen(true);
  }

  if (lessonQuery.isLoading) {
    return (
      <div className="flex gap-4">
        <Skeleton className="hidden h-[70vh] w-[260px] shrink-0 md:block" />
        <Skeleton className="h-[70vh] min-w-0 flex-1" />
      </div>
    );
  }

  if (!lesson) {
    return <div className="p-6 text-error">Leçon introuvable.</div>;
  }

  const currentIndex = moduleLessons.findIndex((item) => item.id === lesson.id);
  const previous = currentIndex > 0 ? moduleLessons[currentIndex - 1] : null;
  const next =
    currentIndex >= 0 && currentIndex < moduleLessons.length - 1
      ? moduleLessons[currentIndex + 1]
      : null;

  const teacherPanel = (
    <Card className="flex h-full min-h-0 flex-col overflow-hidden">
      <div className="flex items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-semibold">Professeur IA</h2>
          <p className="mt-1 text-xs text-secondary">Contexte : {lesson.title}</p>
        </div>
        <Badge tone="success">En ligne</Badge>
      </div>

      <div className="mt-4 flex flex-wrap gap-2">
        {[
          "Explique-moi plus simplement",
          "Donne-moi un autre exemple",
          "Explique chaque ligne",
          content.checkpoint_question || "Interroge-moi sur cette leçon",
        ].map((item) => (
          <button
            key={item}
            type="button"
            onClick={() => askPreset(item)}
            className="rounded-full border border-border bg-background px-3 py-1.5 text-xs text-secondary hover:border-primary hover:text-primary"
          >
            {item}
          </button>
        ))}
      </div>

      <div className="mt-4 flex-1 space-y-3 overflow-y-auto">
        {chat.length === 0 ? (
          <p className="text-sm leading-6 text-secondary">
            Pose une question sur cette leçon. Le professeur connaît le contexte pédagogique actuel.
          </p>
        ) : null}
        {chat.map((item, index) => (
          <div
            key={`${item.role}-${index}`}
            className={cn(
              "whitespace-pre-wrap rounded-2xl px-3 py-2 text-sm leading-6",
              item.role === "user"
                ? "ml-6 bg-primary text-white"
                : "mr-6 bg-primary-soft text-text",
            )}
          >
            {item.content}
          </div>
        ))}
      </div>

      <form className="mt-4 space-y-2" onSubmit={onAsk}>
        <textarea
          className="min-h-24 w-full rounded-xl border border-border bg-background px-3 py-2 text-sm outline-none ring-primary focus:ring-2"
          placeholder="Pose ta question..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
        />
        <Button className="w-full" type="submit" disabled={chatMutation.isPending}>
          {chatMutation.isPending ? "Réflexion..." : "Envoyer"}
        </Button>
      </form>
    </Card>
  );

  const courseNav = (
    <Card className="flex h-full flex-col overflow-hidden p-4">
      <div className="shrink-0">
        <div className="text-[11px] font-semibold uppercase tracking-wide text-secondary">
          Navigation du cours
        </div>
        <div className="mt-2 text-sm font-semibold text-primary">
          Module {lesson.module_order}
        </div>
        <div className="mt-0.5 text-xs leading-5 text-secondary">{lesson.module_title}</div>
      </div>

      <div className="mt-4 min-h-0 flex-1 space-y-1 overflow-y-auto pr-1">
        <div className="mb-2 px-2 text-[11px] font-semibold uppercase tracking-wide text-secondary">
          Leçons
        </div>
        {moduleLessons.map((item) => (
          <Link
            key={item.id}
            to={`/learn/${item.id}`}
            className={cn(
              "block rounded-lg px-2 py-1.5 text-xs leading-5 hover:bg-background hover:text-primary",
              item.id === lesson.id
                ? "bg-primary-soft font-semibold text-primary"
                : "text-secondary",
            )}
          >
            {item.order}. {item.title}
          </Link>
        ))}

        <div className="my-3 border-t border-border" />
        <div className="mb-2 px-2 text-[11px] font-semibold uppercase tracking-wide text-secondary">
          Dans cette leçon
        </div>
        {toc.map((item) => (
          <a
            key={item.id}
            href={`#${item.id}`}
            className="block rounded-lg px-2 py-1.5 text-xs text-secondary hover:bg-background hover:text-primary"
          >
            {item.label}
          </a>
        ))}
      </div>

      <div className="mt-3 shrink-0 space-y-2 border-t border-border pt-3">
        {previous ? (
          <Link to={`/learn/${previous.id}`} className="block truncate text-xs text-primary">
            ← {previous.title}
          </Link>
        ) : null}
        {next ? (
          <Link to={`/learn/${next.id}`} className="block truncate text-xs text-primary">
            {next.title} →
          </Link>
        ) : null}
        <Link to="/courses" className="inline-block text-xs font-medium text-primary">
          Retour aux cours
        </Link>
      </div>
    </Card>
  );

  return (
    <div className="animate-fade-up flex min-h-0 gap-4 lg:h-[calc(100dvh-2.5rem)] lg:overflow-hidden">
      {/* Navigation fixe à gauche — desktop */}
      <aside className="hidden h-full w-[240px] shrink-0 lg:block lg:w-[260px]">
        {courseNav}
      </aside>

      <div className="min-w-0 flex-1 space-y-3 overflow-y-auto pb-8 pr-0 sm:space-y-4 sm:pr-1">
        <div className="flex items-center gap-2 lg:hidden">
          <button
            type="button"
            onClick={openMobileNav}
            className="rounded-xl border border-border bg-surface p-2.5 text-secondary"
            aria-label="Ouvrir le menu"
          >
            <Menu size={20} />
          </button>
          <div className="min-w-0 text-sm font-medium text-text truncate">
            {lesson.title}
          </div>
        </div>

        {/* Navigation compacte mobile / tablette */}
        <Card className="p-3 lg:hidden">
          <div className="line-clamp-1 text-xs font-semibold text-primary">
            Module {lesson.module_order} · {lesson.module_title}
          </div>
          <div className="mt-2 flex gap-2 overflow-x-auto pb-1 [-ms-overflow-style:none] [scrollbar-width:none] [&::-webkit-scrollbar]:hidden">
            {moduleLessons.map((item) => (
              <Link
                key={item.id}
                to={`/learn/${item.id}`}
                className={cn(
                  "max-w-[10rem] shrink-0 truncate rounded-full px-3 py-1.5 text-xs",
                  item.id === lesson.id
                    ? "bg-primary text-white"
                    : "bg-background text-secondary",
                )}
              >
                {item.order}. {item.title}
              </Link>
            ))}
          </div>
          <div className="mt-2 flex gap-2 overflow-x-auto pb-0.5">
            {toc.slice(0, 6).map((item) => (
              <a
                key={item.id}
                href={`#${item.id}`}
                className="shrink-0 rounded-full border border-border bg-surface px-2.5 py-1 text-[11px] text-secondary"
              >
                {item.label}
              </a>
            ))}
          </div>
        </Card>

        <Card className="p-4 sm:p-5">
        <div className="flex flex-wrap items-start justify-between gap-3">
          <div className="min-w-0">
            <Badge>Leçon {lesson.order}</Badge>
            <h1 className="mt-3 text-xl font-semibold sm:text-2xl">{lesson.title}</h1>
            <p className="mt-2 text-sm text-secondary">{lesson.summary}</p>
          </div>
          <Button
            variant="secondary"
            className="2xl:hidden"
            onClick={() => setTeacherOpen((value) => !value)}
          >
            {teacherOpen ? "Masquer le professeur" : "Professeur IA"}
          </Button>
        </div>

        {teacherOpen ? <div className="mt-4 2xl:hidden">{teacherPanel}</div> : null}

        <div className="mt-6 space-y-6">
          <Section id="objectives" title="Objectifs d'apprentissage" icon={<ListChecks size={18} />}>
            <ul className="list-disc space-y-1 pl-5 text-sm leading-6 text-secondary">
              {lesson.objectives.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
            <div className="mt-3">
              <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                Prérequis
              </div>
              <ul className="mt-2 list-disc space-y-1 pl-5 text-sm text-secondary">
                {lesson.prerequisites.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>
          </Section>

          <Section id="intro" title="Introduction" icon={<BookOpenCheck size={18} />}>
            <p className="text-sm leading-7 text-secondary">{content.introduction}</p>
            {content.analogy ? (
              <div className="mt-4 rounded-2xl bg-primary-soft px-4 py-3 text-sm leading-6 text-text">
                <span className="font-semibold text-primary">Analogie : </span>
                {content.analogy}
              </div>
            ) : null}
          </Section>

          <Section id="definitions" title="Définitions" icon={<Lightbulb size={18} />}>
            <div className="space-y-3">
              {(content.definitions || []).map((item) => (
                <div key={item.term} className="rounded-2xl border border-border bg-background px-4 py-3">
                  <div className="font-semibold text-text">{item.term}</div>
                  <p className="mt-1 text-sm leading-6 text-secondary">{item.definition}</p>
                </div>
              ))}
            </div>
          </Section>

          <Section id="explanation" title="Explication détaillée">
            <p className="whitespace-pre-line text-sm leading-7 text-secondary">
              {content.explanation}
            </p>
          </Section>

          <Section id="examples" title="Exemples expliqués" icon={<Code2 size={18} />}>
            <p className="mb-4 text-sm leading-6 text-secondary">
              Lis le code, comprends l’explication, puis suis le parcours ligne par ligne avant
              de tester dans le Code Lab.
            </p>
            <div className="space-y-5">
              {(content.examples || []).map((example, exampleIndex) => {
                const walkthrough =
                  example.walkthrough && example.walkthrough.length > 0
                    ? example.walkthrough
                    : exampleIndex === 0
                      ? content.line_by_line || []
                      : [];

                return (
                  <article
                    key={`${example.title}-${exampleIndex}`}
                    className="overflow-hidden rounded-2xl border border-border bg-background"
                  >
                    <div className="flex flex-wrap items-center gap-2 border-b border-border px-4 py-3">
                      <Badge tone={exampleIndex === 0 ? "primary" : "warning"}>
                        Exemple {exampleIndex + 1}
                      </Badge>
                      <h3 className="text-sm font-semibold text-text">{example.title}</h3>
                    </div>

                    <div className="border-b border-border bg-[#1E2235] px-4 py-4">
                      <div className="mb-2 text-[11px] font-semibold uppercase tracking-wide text-[#93C5FD]">
                        Code
                      </div>
                      <pre className="overflow-x-auto text-sm leading-6 text-[#E8ECFF] font-mono">
                        {example.code}
                      </pre>
                    </div>

                    <div className="space-y-3 px-4 py-4">
                      {example.commentary ? (
                        <div className="rounded-xl bg-primary-soft/60 px-3 py-3">
                          <div className="text-xs font-semibold uppercase tracking-wide text-primary">
                            Ce que fait ce code
                          </div>
                          <p className="mt-1.5 text-sm leading-6 text-text">{example.commentary}</p>
                        </div>
                      ) : null}

                      {example.expected_output ? (
                        <div className="rounded-xl border border-border px-3 py-3">
                          <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                            Sortie / effet attendu
                          </div>
                          <pre className="mt-1.5 whitespace-pre-wrap font-mono text-sm text-text">
                            {example.expected_output}
                          </pre>
                        </div>
                      ) : null}

                      {example.why ? (
                        <div className="rounded-xl bg-[#FFF6E5] px-3 py-3">
                          <div className="text-xs font-semibold uppercase tracking-wide text-[#8A5A10]">
                            Pourquoi cet exemple
                          </div>
                          <p className="mt-1.5 text-sm leading-6 text-[#8A5A10]">{example.why}</p>
                        </div>
                      ) : null}

                      {walkthrough.length > 0 ? (
                        <div>
                          <div className="text-xs font-semibold uppercase tracking-wide text-secondary">
                            Explication ligne par ligne
                          </div>
                          <ol className="mt-2 space-y-2">
                            {walkthrough.map((item, lineIndex) => (
                              <li
                                key={`${exampleIndex}-${item.line}-${lineIndex}`}
                                className="rounded-xl border border-border bg-surface px-3 py-2.5"
                              >
                                <div className="flex items-start gap-2">
                                  <span className="mt-0.5 inline-flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-primary-soft text-[11px] font-semibold text-primary">
                                    {lineIndex + 1}
                                  </span>
                                  <div className="min-w-0 flex-1">
                                    <code className="text-sm text-primary font-mono">
                                      {item.line}
                                    </code>
                                    <p className="mt-1 text-sm leading-6 text-secondary">
                                      {item.explanation}
                                    </p>
                                  </div>
                                </div>
                              </li>
                            ))}
                          </ol>
                        </div>
                      ) : null}

                      <Link
                        to="/code-lab"
                        className="inline-flex text-sm font-medium text-primary hover:underline"
                      >
                        Tester dans le Code Lab →
                      </Link>
                    </div>
                  </article>
                );
              })}
            </div>
          </Section>

          <Section id="errors" title="Erreurs fréquentes" icon={<AlertTriangle size={18} />}>
            <ul className="list-disc space-y-1 pl-5 text-sm leading-6 text-secondary">
              {(content.common_errors || []).map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
            <h3 className="mt-5 text-sm font-semibold">Bonnes pratiques</h3>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-sm leading-6 text-secondary">
              {(content.best_practices || []).map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </Section>

          <Section id="practice" title="Exercices" icon={<Sparkles size={18} />}>
            <div className="grid gap-3 md:grid-cols-2">
              <div className="rounded-2xl border border-border bg-background p-4">
                <div className="text-sm font-semibold">
                  {content.guided_exercise?.title || "Exercice guidé"}
                </div>
                <p className="mt-2 text-sm leading-6 text-secondary">
                  {content.guided_exercise?.statement}
                </p>
              </div>
              <div className="rounded-2xl border border-border bg-background p-4">
                <div className="text-sm font-semibold">
                  {content.autonomous_exercise?.title || "Exercice autonome"}
                </div>
                <p className="mt-2 text-sm leading-6 text-secondary">
                  {content.autonomous_exercise?.statement}
                </p>
              </div>
            </div>
            {content.checkpoint_question ? (
              <div className="mt-4 rounded-2xl bg-[#FFF6E5] px-4 py-3 text-sm leading-6 text-[#8A5A10]">
                <span className="font-semibold">Question de validation : </span>
                {content.checkpoint_question}
              </div>
            ) : null}
            {(content.exam_tips || []).length > 0 ? (
              <div className="mt-4 rounded-2xl bg-primary-soft px-4 py-3 text-sm leading-6 text-text">
                <div className="font-semibold text-primary">Conseil examen</div>
                <ul className="mt-2 list-disc space-y-1 pl-5 text-secondary">
                  {content.exam_tips?.map((tip) => (
                    <li key={tip}>{tip}</li>
                  ))}
                </ul>
              </div>
            ) : null}
          </Section>

          <Section id="summary" title="À retenir" icon={<CheckCircle2 size={18} />}>
            <ul className="list-disc space-y-1 pl-5 text-sm leading-6 text-secondary">
              {(content.summary || []).map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </Section>

          <Section
            id="graded-exercises"
            title="Exercices notés"
            icon={<ClipboardList size={18} />}
          >
            {lessonExercises.length === 0 ? (
              <p className="text-sm leading-6 text-secondary">
                Pas d&apos;exercice noté dédié pour cette leçon. Utilise les exercices guidés
                ci-dessus et le Code Lab, ou ouvre{" "}
                <Link to="/exercises" className="text-primary">
                  tous les exercices
                </Link>
                .
              </p>
            ) : (
              <div className="space-y-4">
                {lessonExercises.map((exercise) => (
                  <div
                    key={exercise.id}
                    className="rounded-2xl border border-border bg-background p-4"
                  >
                    <div className="flex flex-wrap items-center gap-2">
                      <h3 className="text-sm font-semibold text-text">{exercise.title}</h3>
                      <Badge>{exercise.difficulty}</Badge>
                      {exercise.is_guided ? <Badge tone="warning">Guidé</Badge> : null}
                    </div>
                    <p className="mt-2 text-sm leading-6 text-secondary">{exercise.statement}</p>
                    {exercise.objective ? (
                      <p className="mt-2 text-sm text-secondary">
                        <span className="font-medium text-text">Objectif : </span>
                        {exercise.objective}
                      </p>
                    ) : null}
                    {exercise.example ? (
                      <p className="mt-2 text-sm text-secondary">
                        <span className="font-medium text-text">Exemple : </span>
                        {exercise.example}
                      </p>
                    ) : null}
                    {(exercise.hints || []).length > 0 ? (
                      <ul className="mt-3 list-disc space-y-1 pl-5 text-xs text-secondary">
                        {exercise.hints?.slice(0, 2).map((hint) => (
                          <li key={hint}>{hint}</li>
                        ))}
                      </ul>
                    ) : null}
                    <div className="mt-4 flex flex-wrap gap-2">
                      <Link to={`/exercises/${exercise.id}`}>
                        <Button>Ouvrir l&apos;éditeur & soumettre</Button>
                      </Link>
                      <Link to="/code-lab">
                        <Button variant="secondary">Code Lab</Button>
                      </Link>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </Section>

          <Section id="lesson-quiz" title="Questions de la leçon" icon={<HelpCircle size={18} />}>
            {!lessonQuiz || quizQuestions.length === 0 ? (
              <p className="text-sm leading-6 text-secondary">
                Pas de quiz attaché à cette leçon. Explore{" "}
                <Link to="/quizzes" className="text-primary">
                  la banque de quiz
                </Link>{" "}
                ou demande une interrogation au professeur IA.
              </p>
            ) : quizResult ? (
              <div className="space-y-4">
                <div className="rounded-2xl bg-primary-soft px-4 py-3">
                  <div className="text-2xl font-semibold text-primary">
                    {Math.round(quizResult.percentage)}%
                  </div>
                  <p className="mt-1 text-sm text-secondary">
                    Score {quizResult.score}/{quizResult.max_score} · {lessonQuiz.title}
                  </p>
                </div>
                <div className="space-y-2">
                  {(quizResult.details || []).map((item) => (
                    <div
                      key={item.question_id}
                      className="rounded-xl border border-border px-3 py-2 text-sm"
                    >
                      <Badge tone={item.correct ? "success" : "error"}>
                        {item.correct ? "Correct" : "À revoir"}
                      </Badge>
                      {item.explanation ? (
                        <p className="mt-2 text-secondary">{item.explanation}</p>
                      ) : null}
                    </div>
                  ))}
                </div>
                <div className="flex flex-wrap gap-2">
                  <Button
                    variant="secondary"
                    onClick={() => {
                      setQuizResult(null);
                      setQuizAnswers({});
                      setQuizIndex(0);
                    }}
                  >
                    Recommencer
                  </Button>
                  <Link to={`/quizzes/${lessonQuiz.id}`}>
                    <Button variant="soft">Ouvrir le quiz complet</Button>
                  </Link>
                </div>
              </div>
            ) : (
              <div>
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <div className="text-sm font-semibold">{lessonQuiz.title}</div>
                    <p className="mt-1 text-xs text-secondary">
                      Question {quizIndex + 1} / {quizQuestions.length}
                      {lessonQuiz.passing_score
                        ? ` · seuil ${lessonQuiz.passing_score}%`
                        : null}
                    </p>
                  </div>
                  <Link to={`/quizzes/${lessonQuiz.id}`} className="text-xs text-primary">
                    Mode plein écran
                  </Link>
                </div>

                {currentQuizQuestion ? (
                  <>
                    <h3 className="mt-4 text-base font-semibold leading-6">
                      {currentQuizQuestion.statement}
                    </h3>
                    <div className="mt-4 space-y-2">
                      {(currentQuizQuestion.options || []).map((option) => {
                        const selected =
                          quizAnswers[String(currentQuizQuestion.id)] === option.value;
                        return (
                          <button
                            key={String(option.value)}
                            type="button"
                            className={cn(
                              "block w-full rounded-xl border px-4 py-3 text-left text-sm transition",
                              selected
                                ? "border-primary bg-primary-soft"
                                : "border-border hover:border-primary",
                            )}
                            onClick={() =>
                              setQuizAnswers((prev) => ({
                                ...prev,
                                [String(currentQuizQuestion.id)]: option.value,
                              }))
                            }
                          >
                            {option.label}
                          </button>
                        );
                      })}
                    </div>
                    <div className="mt-5 flex flex-wrap gap-2">
                      <Button
                        variant="secondary"
                        disabled={quizIndex === 0}
                        onClick={() => setQuizIndex((value) => Math.max(0, value - 1))}
                      >
                        Précédent
                      </Button>
                      {quizIndex < quizQuestions.length - 1 ? (
                        <Button onClick={() => setQuizIndex((value) => value + 1)}>
                          Suivant
                        </Button>
                      ) : (
                        <Button
                          onClick={() => quizSubmitMutation.mutate()}
                          disabled={quizSubmitMutation.isPending}
                        >
                          {quizSubmitMutation.isPending ? "Correction..." : "Soumettre le quiz"}
                        </Button>
                      )}
                    </div>
                  </>
                ) : null}
              </div>
            )}
          </Section>
        </div>

        <div className="mt-8 flex flex-wrap gap-3">
          <Button onClick={() => completeMutation.mutate()} disabled={completeMutation.isPending}>
            {completeMutation.isSuccess ? "Leçon terminée" : "Marquer comme terminée"}
          </Button>
          <Link to="/code-lab?template=hello">
            <Button variant="secondary">Pratiquer dans le Code Lab</Button>
          </Link>
          {lessonQuiz ? (
            <a href="#lesson-quiz">
              <Button variant="soft">Répondre aux questions</Button>
            </a>
          ) : null}
          {next ? (
            <Link to={`/learn/${next.id}`}>
              <Button variant="soft">Leçon suivante</Button>
            </Link>
          ) : null}
        </div>
        </Card>
      </div>

      <aside className="hidden h-full w-[300px] shrink-0 overflow-hidden 2xl:block">
        {teacherPanel}
      </aside>
    </div>
  );
}
