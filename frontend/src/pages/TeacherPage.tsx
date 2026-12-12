import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useMemo, useState, type FormEvent } from "react";
import { Brain, Plus, Sparkles } from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import type { ProgressStatistics } from "@/types";
import { cn } from "@/utils/cn";

const modes = [
  {
    id: "teach",
    label: "Cours",
    description: "Enseigne progressivement et attend tes réponses",
  },
  {
    id: "question",
    label: "Questions",
    description: "Pose librement tes questions",
  },
  {
    id: "explain_code",
    label: "Expliquer du code",
    description: "Découpe un programme ligne par ligne",
  },
  {
    id: "correct",
    label: "Corriger",
    description: "Indices puis correction, jamais la solution d'abord",
  },
  {
    id: "quiz",
    label: "Interrogation",
    description: "Une question à la fois, comme un oral",
  },
  {
    id: "review",
    label: "Révision",
    description: "Plan ciblé avant le 14 décembre",
  },
  {
    id: "exam",
    label: "Examen",
    description: "Simulation sans révéler la réponse tout de suite",
  },
];

type ChatItem = { role: string; content: string };

type ConversationSummary = {
  id: number;
  title: string;
  mode: string;
  lesson_title?: string;
  updated_at: string;
};

export function TeacherPage() {
  const { openMobileNav } = usePageChrome();
  const queryClient = useQueryClient();
  const [mode, setMode] = useState("teach");
  const [message, setMessage] = useState("");
  const [conversationId, setConversationId] = useState<number | null>(null);
  const [chat, setChat] = useState<ChatItem[]>([]);
  const [suggestions, setSuggestions] = useState<string[]>([]);
  const [activeLessonTitle, setActiveLessonTitle] = useState<string>("");

  const statsQuery = useQuery({
    queryKey: ["progress-statistics"],
    queryFn: async () => {
      const { data } = await api.get<ProgressStatistics>("/progress/statistics/");
      return data;
    },
  });

  const conversationsQuery = useQuery({
    queryKey: ["ai-conversations"],
    queryFn: async () => {
      const { data } = await api.get<{ results: ConversationSummary[] }>("/ai/conversations/");
      return data.results;
    },
  });

  const resume = statsQuery.data?.resume_lesson;
  const currentMode = useMemo(() => modes.find((item) => item.id === mode), [mode]);

  useEffect(() => {
    if (resume?.title) {
      setActiveLessonTitle((prev) => prev || resume.title);
    }
  }, [resume?.title]);

  const chatMutation = useMutation({
    mutationFn: async (text: string) => {
      const { data } = await api.post<{
        reply: string;
        conversation_id: number;
        suggestions?: string[];
        context?: { lesson_title?: string; module_title?: string };
      }>("/ai/chat/", {
        message: text,
        mode,
        conversation_id: conversationId,
        context: {
          title: "Session professeur",
          lesson_id: resume?.id,
          lesson_title: resume?.title,
          module_title: resume?.module_title,
        },
      });
      return data;
    },
    onSuccess: async (data, text) => {
      setConversationId(data.conversation_id);
      setChat((prev) => [...prev, { role: "user", content: text }, { role: "assistant", content: data.reply }]);
      setSuggestions(data.suggestions || []);
      if (data.context?.lesson_title) {
        setActiveLessonTitle(data.context.lesson_title);
      }
      setMessage("");
      await queryClient.invalidateQueries({ queryKey: ["ai-conversations"] });
    },
  });

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (!message.trim()) return;
    await chatMutation.mutateAsync(message.trim());
  }

  async function loadConversation(id: number) {
    const { data } = await api.get<{
      id: number;
      mode: string;
      messages: ChatItem[];
      suggestions?: string[];
      context?: { lesson_title?: string };
    }>(`/ai/conversations/${id}/`);
    setConversationId(data.id);
    setMode(data.mode);
    setChat(data.messages.map((item) => ({ role: item.role, content: item.content })));
    setSuggestions(data.suggestions || []);
    setActiveLessonTitle(data.context?.lesson_title || "");
  }

  function startNewConversation(nextMode = mode) {
    setConversationId(null);
    setChat([]);
    setSuggestions([]);
    setMode(nextMode);
  }

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Mon professeur IA"
        subtitle="Enseigne progressivement, interroge et corrige avec le contexte de tes cours"
        onMenuClick={openMobileNav}
      />

      <div className="mb-4 flex flex-wrap items-center gap-2">
        {modes.map((item) => (
          <button
            key={item.id}
            type="button"
            onClick={() => {
              setMode(item.id);
              if (chat.length === 0) setConversationId(null);
            }}
            className={cn(
              "rounded-full px-3 py-1.5 text-sm transition",
              mode === item.id
                ? "bg-primary text-white"
                : "border border-border bg-surface text-secondary hover:border-primary hover:text-primary",
            )}
          >
            {item.label}
          </button>
        ))}
        <Button variant="secondary" size="sm" onClick={() => startNewConversation()}>
          <Plus size={14} />
          Nouvelle session
        </Button>
      </div>

      <div className="grid gap-4 xl:grid-cols-[280px_minmax(0,1fr)]">
        <div className="space-y-4">
          <Card>
            <div className="flex items-center gap-3">
              <div className="rounded-2xl bg-primary p-3 text-white">
                <Brain size={18} />
              </div>
              <div>
                <div className="font-semibold">Contexte actif</div>
                <div className="text-xs text-secondary">Basé sur ta progression réelle</div>
              </div>
            </div>
            <div className="mt-4 space-y-2 text-sm">
              <div className="rounded-xl bg-background px-3 py-2">
                <div className="text-xs text-secondary">Leçon</div>
                <div className="font-medium">{activeLessonTitle || resume?.title || "Parcours Flutter"}</div>
              </div>
              <div className="rounded-xl bg-background px-3 py-2">
                <div className="text-xs text-secondary">Module</div>
                <div className="font-medium">{resume?.module_title || "Préparation examen"}</div>
              </div>
              <div className="rounded-xl bg-background px-3 py-2">
                <div className="text-xs text-secondary">Mode</div>
                <div className="font-medium">{currentMode?.label}</div>
                <p className="mt-1 text-xs leading-5 text-secondary">{currentMode?.description}</p>
              </div>
            </div>
          </Card>

          <Card>
            <div className="mb-3 flex items-center justify-between">
              <h3 className="font-semibold">Historique</h3>
              <Badge tone="neutral">{conversationsQuery.data?.length ?? 0}</Badge>
            </div>
            <div className="max-h-72 space-y-2 overflow-y-auto">
              {(conversationsQuery.data?.length ?? 0) === 0 ? (
                <p className="text-sm text-secondary">Aucune conversation pour le moment.</p>
              ) : (
                conversationsQuery.data?.map((item) => (
                  <button
                    key={item.id}
                    type="button"
                    onClick={() => void loadConversation(item.id)}
                    className={cn(
                      "w-full rounded-xl border px-3 py-2 text-left transition",
                      conversationId === item.id
                        ? "border-primary bg-primary-soft"
                        : "border-border bg-background hover:border-primary",
                    )}
                  >
                    <div className="truncate text-sm font-medium">{item.title}</div>
                    <div className="mt-1 text-xs text-secondary">
                      {item.lesson_title || item.mode}
                    </div>
                  </button>
                ))
              )}
            </div>
          </Card>
        </div>

        <Card className="flex min-h-[70vh] flex-col">
          <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-2">
              <Sparkles size={18} className="text-primary" />
              <div>
                <div className="font-semibold">Session pédagogique</div>
                <div className="text-xs text-secondary">
                  Le professeur attend tes réponses avant d'avancer trop loin
                </div>
              </div>
            </div>
            <Badge tone="success">En ligne</Badge>
          </div>

          {(suggestions.length > 0 || chat.length === 0) && (
            <div className="mb-4 flex flex-wrap gap-2">
              {(suggestions.length
                ? suggestions
                : [
                    `Enseigne-moi ${resume?.title || "les bases Dart"} étape par étape`,
                    "Interroge-moi comme à l'oral",
                    "Fais-moi un plan de révision jusqu'au 14 décembre",
                  ]
              ).map((item) => (
                <button
                  key={item}
                  type="button"
                  onClick={() => void chatMutation.mutateAsync(item)}
                  className="rounded-full border border-border bg-background px-3 py-1.5 text-xs text-secondary hover:border-primary hover:text-primary"
                >
                  {item}
                </button>
              ))}
            </div>
          )}

          <div className="flex-1 space-y-3 overflow-y-auto">
            {chat.length === 0 ? (
              <div className="rounded-2xl bg-primary-soft px-4 py-4 text-sm leading-6 text-text">
                Bonjour. Je vais t'enseigner comme un vrai formateur : explication, exemple, puis
                question. Sans clé API, le professeur local reste actif. Avec `AI_API_KEY`, le modèle
                distant prend le relais.
              </div>
            ) : null}
            {chat.map((item, index) => (
              <div
                key={`${item.role}-${index}`}
                className={cn(
                  "whitespace-pre-wrap rounded-2xl px-4 py-3 text-sm leading-6",
                  item.role === "user" || item.role === "USER"
                    ? "ml-8 bg-primary text-white"
                    : "mr-8 bg-[#EEF1FB] text-text",
                )}
              >
                {item.content}
              </div>
            ))}
          </div>

          <form className="mt-4 flex gap-3" onSubmit={onSubmit}>
            <input
              className="flex-1 rounded-xl border border-border bg-background px-3 py-2.5 text-sm outline-none ring-primary focus:ring-2"
              placeholder={
                mode === "quiz"
                  ? "Écris ta réponse à la question..."
                  : mode === "correct"
                    ? "Colle ton code ou décris ton erreur..."
                    : "Écris ton message..."
              }
              value={message}
              onChange={(e) => setMessage(e.target.value)}
            />
            <Button type="submit" disabled={chatMutation.isPending}>
              {chatMutation.isPending ? "..." : "Envoyer"}
            </Button>
          </form>
        </Card>
      </div>
    </div>
  );
}
