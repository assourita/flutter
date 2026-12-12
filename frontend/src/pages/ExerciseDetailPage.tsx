import Editor from "@monaco-editor/react";
import { useMutation, useQuery } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { AppHeader } from "@/layouts/AppHeader";
import { Badge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { usePageChrome } from "@/hooks/usePageChrome";
import { api } from "@/services/api";

type TestResult = {
  id?: string;
  label: string;
  passed: boolean;
};

export function ExerciseDetailPage() {
  const { exerciseId } = useParams();
  const { openMobileNav } = usePageChrome();
  const [code, setCode] = useState("void main() {\n  // ton code ici\n}\n");
  const [feedback, setFeedback] = useState("");
  const [hint, setHint] = useState("");
  const [tests, setTests] = useState<TestResult[]>([]);
  const [score, setScore] = useState<number | null>(null);
  const [passed, setPassed] = useState(false);
  const [correction, setCorrection] = useState("");

  const query = useQuery({
    queryKey: ["exercise", exerciseId],
    queryFn: async () => {
      const { data } = await api.get(`/exercises/${exerciseId}/`);
      return data;
    },
    enabled: Boolean(exerciseId),
  });

  useEffect(() => {
    if (query.data?.starter_code) {
      setCode(query.data.starter_code);
    }
  }, [query.data?.starter_code]);

  const submitMutation = useMutation({
    mutationFn: async (reveal: boolean) => {
      const { data } = await api.post(`/exercises/${exerciseId}/submit/`, { code, reveal });
      return data;
    },
    onSuccess: (data) => {
      setFeedback(data.feedback || "Tentative enregistrée.");
      setHint(data.hint || "");
      setTests(data.tests || data.result?.tests || []);
      setScore(data.score ?? null);
      setPassed(Boolean(data.passed));
      setCorrection(data.correction || "");
    },
  });

  return (
    <div className="animate-fade-up">
      <AppHeader
        title={query.data?.title || "Exercice"}
        subtitle={query.data?.lesson_title}
        onMenuClick={openMobileNav}
      />

      <div className="grid gap-4 xl:grid-cols-2">
        <Card>
          <div className="flex flex-wrap gap-2">
            <Badge>{query.data?.difficulty || "beginner"}</Badge>
            {query.data?.is_guided ? <Badge tone="warning">Guidé</Badge> : null}
          </div>
          <h3 className="mt-4 font-semibold">Énoncé</h3>
          <p className="mt-3 text-sm leading-6 text-secondary">{query.data?.statement}</p>
          {query.data?.objective ? (
            <p className="mt-3 text-sm text-secondary">
              <span className="font-medium text-text">Objectif : </span>
              {query.data.objective}
            </p>
          ) : null}
          {query.data?.instructions ? (
            <p className="mt-3 text-sm leading-6 text-secondary">{query.data.instructions}</p>
          ) : null}
          {query.data?.example ? (
            <div className="mt-4 rounded-2xl bg-background px-4 py-3 text-sm text-secondary">
              <span className="font-medium text-text">Exemple attendu : </span>
              {query.data.example}
            </div>
          ) : null}
          {(query.data?.hints || []).length > 0 ? (
            <div className="mt-4">
              <div className="text-sm font-semibold">Indices disponibles</div>
              <ul className="mt-2 list-disc space-y-1 pl-5 text-sm text-secondary">
                {query.data.hints.map((item: string) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>
          ) : null}
          <Link to="/code-lab" className="mt-5 inline-block text-sm text-primary">
            Ouvrir aussi dans le Code Lab
          </Link>
        </Card>

        <Card>
          <Editor
            height="320px"
            defaultLanguage="dart"
            theme="vs-dark"
            value={code}
            onChange={(value) => setCode(value || "")}
            options={{ fontFamily: "JetBrains Mono", fontSize: 14, minimap: { enabled: false } }}
          />
          <div className="mt-4 flex flex-wrap gap-2">
            <Button onClick={() => submitMutation.mutate(false)} disabled={submitMutation.isPending}>
              {submitMutation.isPending ? "Correction..." : "Soumettre"}
            </Button>
            <Button
              variant="secondary"
              onClick={() => submitMutation.mutate(true)}
              disabled={submitMutation.isPending}
            >
              Voir la correction
            </Button>
          </div>

          {score !== null ? (
            <div className="mt-4 rounded-2xl bg-background px-4 py-3 text-sm">
              Score automatique : <span className="font-semibold">{score}%</span>{" "}
              {passed ? <Badge tone="success">Réussi</Badge> : <Badge tone="warning">À reprendre</Badge>}
            </div>
          ) : null}

          {feedback ? <p className="mt-3 text-sm leading-6 text-secondary">{feedback}</p> : null}
          {hint ? (
            <p className="mt-2 rounded-xl bg-[#FFF6E5] px-3 py-2 text-sm text-[#8A5A10]">Indice : {hint}</p>
          ) : null}

          {tests.length > 0 ? (
            <div className="mt-4 space-y-2">
              {tests.map((test) => (
                <div
                  key={`${test.id}-${test.label}`}
                  className="flex items-center justify-between rounded-xl border border-border px-3 py-2 text-sm"
                >
                  <span>{test.label}</span>
                  <Badge tone={test.passed ? "success" : "error"}>{test.passed ? "OK" : "KO"}</Badge>
                </div>
              ))}
            </div>
          ) : null}

          {correction ? (
            <div className="mt-4">
              <div className="text-sm font-semibold">Correction</div>
              <pre className="mt-2 overflow-x-auto rounded-2xl bg-[#1E2235] p-4 text-sm text-[#E8ECFF] font-mono">
                {correction}
              </pre>
            </div>
          ) : null}
        </Card>
      </div>
    </div>
  );
}
