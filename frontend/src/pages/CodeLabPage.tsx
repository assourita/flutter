import Editor from "@monaco-editor/react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import {
  Brain,
  Play,
  RotateCcw,
  Save,
  Sparkles,
  Wand2,
} from "lucide-react";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";
import { cn } from "@/utils/cn";

const DEFAULT_CODE = `void main() {
  final name = 'Flutter Learning Studio';
  print('Hello from \$name');
}
`;

type Template = {
  id: string;
  title: string;
  description: string;
  topic: string;
  source: string;
};

type Snippet = {
  id: number;
  title: string;
  language: string;
  source: string;
  updated_at: string;
};

type OutputTab = "console" | "errors" | "teacher";

export function CodeLabPage() {
  const { openMobileNav } = usePageChrome();
  const queryClient = useQueryClient();
  const [searchParams, setSearchParams] = useSearchParams();
  const [code, setCode] = useState(DEFAULT_CODE);
  const [title, setTitle] = useState("main.dart");
  const [snippetId, setSnippetId] = useState<number | null>(null);
  const [stdout, setStdout] = useState("");
  const [stderr, setStderr] = useState("");
  const [hint, setHint] = useState("");
  const [warnings, setWarnings] = useState<string[]>([]);
  const [status, setStatus] = useState("Prêt");
  const [teacherReply, setTeacherReply] = useState("");
  const [activeTab, setActiveTab] = useState<OutputTab>("console");

  const templatesQuery = useQuery({
    queryKey: ["code-templates"],
    queryFn: async () => {
      const { data } = await api.get<{ results: Template[] }>("/code/templates/");
      return data.results;
    },
  });

  const snippetsQuery = useQuery({
    queryKey: ["code-snippets"],
    queryFn: async () => {
      const { data } = await api.get<Snippet[] | { results: Snippet[] }>("/code/snippets/");
      return Array.isArray(data) ? data : data.results;
    },
  });

  const selectedTemplateId = searchParams.get("template");

  useEffect(() => {
    if (!selectedTemplateId || !templatesQuery.data) return;
    const template = templatesQuery.data.find((item) => item.id === selectedTemplateId);
    if (!template) return;
    setCode(template.source);
    setTitle(`${template.id}.dart`);
    setSnippetId(null);
    setStdout("");
    setStderr("");
    setHint("");
    setWarnings([]);
    setTeacherReply("");
    setStatus("Modèle chargé");
    setActiveTab("console");
  }, [selectedTemplateId, templatesQuery.data]);

  const runMutation = useMutation({
    mutationFn: async () => {
      const { data } = await api.post<{
        stdout: string;
        stderr: string;
        status: string;
        duration_ms: number;
        warnings?: string[];
        hint?: string;
      }>("/code/run/", { source: code, snippet_id: snippetId });
      return data;
    },
    onSuccess: (data) => {
      setStdout(data.stdout || "");
      setStderr(data.stderr || "");
      setWarnings(data.warnings || []);
      setHint(data.hint || "");
      setStatus(
        data.status === "success"
          ? `OK · ${data.duration_ms} ms`
          : `Erreur · ${data.duration_ms} ms`,
      );
      setActiveTab(data.status === "success" ? "console" : "errors");
    },
  });

  const saveMutation = useMutation({
    mutationFn: async () => {
      if (snippetId) {
        const { data } = await api.patch<Snippet>(`/code/snippets/${snippetId}/`, {
          title,
          source: code,
          language: "dart",
        });
        return data;
      }
      const { data } = await api.post<Snippet>("/code/snippets/", {
        title,
        source: code,
        language: "dart",
      });
      return data;
    },
    onSuccess: async (data) => {
      setSnippetId(data.id);
      setStatus("Sauvegardé");
      await queryClient.invalidateQueries({ queryKey: ["code-snippets"] });
    },
  });

  const explainMutation = useMutation({
    mutationFn: async () => {
      const { data } = await api.post<{ reply: string }>("/ai/explain-code/", {
        code,
        context: { title: "Code Lab", topic: title },
      });
      return data.reply;
    },
    onSuccess: (reply) => {
      setTeacherReply(reply);
      setActiveTab("teacher");
      setStatus("Expliqué");
    },
  });

  const correctMutation = useMutation({
    mutationFn: async () => {
      const { data } = await api.post<{ reply: string }>("/ai/correct-code/", {
        code,
        statement: "Analyse mon programme Dart du Code Lab.",
        context: {
          title: "Code Lab",
          topic: title,
          stderr,
          stdout,
        },
      });
      return data.reply;
    },
    onSuccess: (reply) => {
      setTeacherReply(reply);
      setActiveTab("teacher");
      setStatus("Corrigé");
    },
  });

  function loadTemplate(template: Template) {
    setSearchParams({ template: template.id });
    setCode(template.source);
    setTitle(`${template.id}.dart`);
    setSnippetId(null);
    setStdout("");
    setStderr("");
    setHint("");
    setWarnings([]);
    setTeacherReply("");
    setStatus("Modèle chargé");
    setActiveTab("console");
  }

  function loadSnippet(snippet: Snippet) {
    setCode(snippet.source);
    setTitle(snippet.title);
    setSnippetId(snippet.id);
    setSearchParams({});
    setStatus("Snippet chargé");
  }

  function resetLab() {
    setCode(DEFAULT_CODE);
    setTitle("main.dart");
    setSnippetId(null);
    setSearchParams({});
    setStdout("");
    setStderr("");
    setHint("");
    setWarnings([]);
    setTeacherReply("");
    setStatus("Réinitialisé");
    setActiveTab("console");
  }

  const busy =
    runMutation.isPending ||
    saveMutation.isPending ||
    explainMutation.isPending ||
    correctMutation.isPending;

  return (
    <div className="animate-fade-up flex min-h-0 lg:h-[calc(100dvh-2.5rem)] flex-col gap-4 lg:overflow-hidden">
      <AppHeader
        title="Code Lab"
        subtitle="Écris · exécute · corrige ton Dart"
        onMenuClick={openMobileNav}
      />

      <div className="flex gap-2 overflow-x-auto pb-1 lg:hidden">
        {(templatesQuery.data || []).slice(0, 8).map((template) => (
          <button
            key={template.id}
            type="button"
            onClick={() => loadTemplate(template)}
            className={cn(
              "shrink-0 rounded-full border px-3 py-1.5 text-xs",
              selectedTemplateId === template.id
                ? "border-primary bg-primary text-white"
                : "border-border bg-surface text-secondary",
            )}
          >
            {template.title}
          </button>
        ))}
      </div>

      <div className="grid min-h-0 flex-1 gap-4 lg:grid-cols-[240px_minmax(0,1fr)]">
        <aside className="hidden min-h-0 flex-col gap-3 overflow-hidden lg:flex">
          <Card className="flex min-h-0 flex-1 flex-col overflow-hidden p-4">
            <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Modèles
            </div>
            <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
              {templatesQuery.data?.map((template) => (
                <button
                  key={template.id}
                  type="button"
                  onClick={() => loadTemplate(template)}
                  className={cn(
                    "w-full rounded-xl border px-3 py-2 text-left transition",
                    selectedTemplateId === template.id
                      ? "border-primary bg-primary-soft"
                      : "border-border bg-background hover:border-primary",
                  )}
                >
                  <div className="text-sm font-medium">{template.title}</div>
                  <div className="mt-1 line-clamp-2 text-xs text-secondary">
                    {template.description}
                  </div>
                </button>
              ))}
            </div>
          </Card>

          <Card className="flex max-h-[34%] min-h-0 flex-col overflow-hidden p-4">
            <div className="shrink-0 text-xs font-semibold uppercase tracking-wide text-secondary">
              Sauvegardes
            </div>
            <div className="mt-3 min-h-0 flex-1 space-y-2 overflow-y-auto pr-1">
              {(snippetsQuery.data?.length ?? 0) === 0 ? (
                <p className="text-xs text-secondary">Aucune sauvegarde.</p>
              ) : (
                snippetsQuery.data?.map((snippet) => (
                  <button
                    key={snippet.id}
                    type="button"
                    onClick={() => loadSnippet(snippet)}
                    className={cn(
                      "w-full rounded-xl border px-3 py-2 text-left",
                      snippetId === snippet.id
                        ? "border-primary bg-primary-soft"
                        : "border-border bg-background hover:border-primary",
                    )}
                  >
                    <div className="truncate text-sm font-medium">{snippet.title}</div>
                    <div className="mt-1 text-[11px] text-secondary">
                      {new Date(snippet.updated_at).toLocaleString("fr-FR")}
                    </div>
                  </button>
                ))
              )}
            </div>
          </Card>
        </aside>

        <Card className="flex min-h-0 flex-col overflow-hidden p-3 sm:p-4">
          <div className="flex shrink-0 flex-wrap items-center gap-2 border-b border-border pb-3">
            <input
              className="min-w-0 flex-1 rounded-xl border border-border bg-background px-3 py-2 text-sm outline-none ring-primary focus:ring-2"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="Nom du fichier"
            />
            <Button onClick={() => runMutation.mutate()} disabled={busy} className="flex-1 sm:flex-none">
              <Play size={16} />
              {runMutation.isPending ? "..." : "Exécuter"}
            </Button>
            <Button variant="secondary" onClick={() => saveMutation.mutate()} disabled={busy} className="hidden sm:inline-flex">
              <Save size={16} />
              Sauver
            </Button>
            <Button variant="secondary" onClick={resetLab} disabled={busy} className="hidden sm:inline-flex">
              <RotateCcw size={16} />
              Reset
            </Button>
            <Button variant="soft" onClick={() => explainMutation.mutate()} disabled={busy} size="sm">
              <Sparkles size={16} />
              <span className="hidden xs:inline">Expliquer</span>
            </Button>
            <Button variant="soft" onClick={() => correctMutation.mutate()} disabled={busy} size="sm">
              <Wand2 size={16} />
              <span className="hidden sm:inline">Corriger</span>
            </Button>
            <Badge tone="neutral" className="ml-auto hidden sm:inline-flex">
              {status}
            </Badge>
          </div>

          <div className="mt-3 h-[42vh] min-h-[220px] overflow-hidden rounded-2xl border border-border lg:h-auto lg:min-h-0 lg:flex-1">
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
                  ["console", "Console"],
                  ["errors", "Erreurs"],
                  ["teacher", "Professeur"],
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
                </button>
              ))}
            </div>

            <div className="max-h-40 overflow-y-auto bg-[#111827] p-3 text-sm font-mono lg:max-h-44">
              {activeTab === "console" ? (
                <pre className="whitespace-pre-wrap text-[#D1FAE5]">
                  {stdout || "Clique sur Exécuter pour voir la sortie."}
                </pre>
              ) : null}

              {activeTab === "errors" ? (
                <div className="space-y-2">
                  <pre className="whitespace-pre-wrap text-[#FECACA]">
                    {stderr || "Aucune erreur."}
                  </pre>
                  {warnings.length > 0 ? (
                    <div className="rounded-lg bg-[#1F2937] px-3 py-2 text-xs text-[#FDE68A]">
                      {warnings.map((item) => (
                        <div key={item}>• {item}</div>
                      ))}
                    </div>
                  ) : null}
                  {hint ? (
                    <div className="rounded-lg bg-[#1E3A5F] px-3 py-2 text-xs text-[#BFDBFE]">
                      {hint}
                    </div>
                  ) : null}
                </div>
              ) : null}

              {activeTab === "teacher" ? (
                <div className="space-y-2 text-[#E5E7EB]">
                  <div className="flex items-center gap-2 text-[11px] uppercase tracking-wide text-[#93C5FD]">
                    <Brain size={13} />
                    Analyse
                  </div>
                  <pre className="whitespace-pre-wrap font-sans text-sm leading-6">
                    {teacherReply ||
                      "Utilise Expliquer ou Corriger pour afficher l'analyse ici."}
                  </pre>
                </div>
              ) : null}
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
}
