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
  const [status, setStatus] = useState("idle");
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
    setStatus("template-loaded");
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
      setStatus(`${data.status} · ${data.duration_ms}ms`);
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
      setStatus("saved");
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
      setStatus("explained");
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
      setStatus("corrected");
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
    setStatus("template-loaded");
    setActiveTab("console");
  }

  function loadSnippet(snippet: Snippet) {
    setCode(snippet.source);
    setTitle(snippet.title);
    setSnippetId(snippet.id);
    setSearchParams({});
    setStatus("snippet-loaded");
  }

  const busy =
    runMutation.isPending ||
    saveMutation.isPending ||
    explainMutation.isPending ||
    correctMutation.isPending;

  return (
    <div className="animate-fade-up">
      <AppHeader
        title="Code Lab"
        subtitle="Écris, exécute, sauvegarde et fais analyser ton Dart console"
        onMenuClick={openMobileNav}
      />

      <div className="grid gap-4 xl:grid-cols-[260px_minmax(0,1fr)]">
        <div className="space-y-4">
          <Card>
            <h3 className="font-semibold">Modèles d'examen</h3>
            <p className="mt-1 text-xs text-secondary">Exemples prêts à exécuter</p>
            <div className="mt-3 max-h-80 space-y-2 overflow-y-auto">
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
                  <div className="mt-1 text-xs text-secondary">{template.description}</div>
                  <Badge className="mt-2" tone="neutral">
                    {template.topic}
                  </Badge>
                </button>
              ))}
            </div>
          </Card>

          <Card>
            <h3 className="font-semibold">Mes sauvegardes</h3>
            <div className="mt-3 max-h-56 space-y-2 overflow-y-auto">
              {(snippetsQuery.data?.length ?? 0) === 0 ? (
                <p className="text-sm text-secondary">Aucun snippet sauvegardé.</p>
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
                    <div className="mt-1 text-xs text-secondary">
                      {new Date(snippet.updated_at).toLocaleString("fr-FR")}
                    </div>
                  </button>
                ))
              )}
            </div>
          </Card>
        </div>

        <Card>
          <div className="mb-4 flex flex-wrap items-center gap-2">
            <input
              className="min-w-[160px] flex-1 rounded-xl border border-border bg-background px-3 py-2 text-sm outline-none ring-primary focus:ring-2"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="Nom du fichier"
            />
            <Button onClick={() => runMutation.mutate()} disabled={busy}>
              <Play size={16} />
              {runMutation.isPending ? "Exécution..." : "Exécuter"}
            </Button>
            <Button variant="secondary" onClick={() => saveMutation.mutate()} disabled={busy}>
              <Save size={16} />
              {saveMutation.isPending ? "..." : "Sauvegarder"}
            </Button>
            <Button
              variant="secondary"
              onClick={() => {
                setCode(DEFAULT_CODE);
                setTitle("main.dart");
                setSnippetId(null);
                setSearchParams({});
                setStdout("");
                setStderr("");
                setHint("");
                setWarnings([]);
                setTeacherReply("");
                setStatus("reset");
              }}
            >
              <RotateCcw size={16} />
              Réinitialiser
            </Button>
            <Button
              variant="soft"
              onClick={() => explainMutation.mutate()}
              disabled={busy}
            >
              <Sparkles size={16} />
              Expliquer
            </Button>
            <Button
              variant="soft"
              onClick={() => correctMutation.mutate()}
              disabled={busy}
            >
              <Wand2 size={16} />
              Corriger
            </Button>
          </div>

          <div className="overflow-hidden rounded-2xl border border-border">
            <Editor
              height="440px"
              defaultLanguage="dart"
              theme="vs-dark"
              value={code}
              onChange={(value) => setCode(value || "")}
              options={{
                fontFamily: "JetBrains Mono",
                fontSize: 14,
                minimap: { enabled: false },
                automaticLayout: true,
                tabSize: 2,
                scrollBeyondLastLine: false,
              }}
            />
          </div>

          <div className="mt-4 flex flex-wrap gap-2">
            {(
              [
                ["console", "Console"],
                ["errors", "Erreurs"],
                ["teacher", "Professeur IA"],
              ] as const
            ).map(([id, label]) => (
              <button
                key={id}
                type="button"
                onClick={() => setActiveTab(id)}
                className={cn(
                  "rounded-full px-3 py-1.5 text-xs font-medium",
                  activeTab === id
                    ? "bg-primary text-white"
                    : "border border-border bg-background text-secondary",
                )}
              >
                {label}
              </button>
            ))}
            <Badge tone="neutral" className="ml-auto">
              {status}
            </Badge>
          </div>

          <div className="mt-3 rounded-2xl border border-border bg-[#111827] p-4 text-sm font-mono">
            {activeTab === "console" ? (
              <pre className="whitespace-pre-wrap text-[#D1FAE5]">
                {stdout || "Aucune sortie pour le moment. Clique sur Exécuter."}
              </pre>
            ) : null}

            {activeTab === "errors" ? (
              <div className="space-y-3">
                <pre className="whitespace-pre-wrap text-[#FECACA]">
                  {stderr || "Aucune erreur."}
                </pre>
                {warnings.length > 0 ? (
                  <div className="rounded-xl bg-[#1F2937] px-3 py-2 text-[#FDE68A]">
                    {warnings.map((item) => (
                      <div key={item}>• {item}</div>
                    ))}
                  </div>
                ) : null}
                {hint ? (
                  <div className="rounded-xl bg-[#1E3A5F] px-3 py-2 text-[#BFDBFE]">
                    {hint}
                  </div>
                ) : null}
              </div>
            ) : null}

            {activeTab === "teacher" ? (
              <div className="space-y-3 text-[#E5E7EB]">
                <div className="flex items-center gap-2 text-xs uppercase tracking-wide text-[#93C5FD]">
                  <Brain size={14} />
                  Analyse pédagogique
                </div>
                <pre className="whitespace-pre-wrap font-sans text-sm leading-6">
                  {teacherReply ||
                    "Demande une explication ou une correction pour voir l'analyse du professeur ici."}
                </pre>
              </div>
            ) : null}
          </div>
        </Card>
      </div>
    </div>
  );
}
