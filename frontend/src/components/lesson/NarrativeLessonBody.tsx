import { Link } from "react-router-dom";
import { Clock3, ListChecks, Sparkles } from "lucide-react";
import { Badge } from "@/components/ui/Badge";
import { cn } from "@/utils/cn";

type Block =
  | { type: "prose"; text: string }
  | { type: "code"; title?: string; code: string; result?: string | null }
  | { type: "table"; headers: string[]; rows: string[][]; caption?: string }
  | { type: "callout"; variant?: "remember" | "tip" | "warning"; title?: string; text: string }
  | { type: "exercise"; title?: string; statement: string; hint?: string };

type Section = {
  id: string;
  title: string;
  blocks: Block[];
};

type Chapter = {
  number: string;
  title: string;
  sections: Section[];
};

export type NarrativeContent = {
  format?: string;
  course_label?: string;
  level?: string;
  duration_minutes?: number;
  hook?: string;
  objectives?: string[];
  prerequisites?: string[];
  program?: Array<{ step: number; content: string; minutes: number }>;
  chapters?: Chapter[];
  exam_sheet?: Array<{ question: string; answer: string }>;
  checklist?: string[];
  next_hint?: string;
  source?: string;
};

function renderRichText(text: string) {
  // Support léger du **gras** markdown
  const parts = text.split(/(\*\*[^*]+\*\*)/g);
  return parts.map((part, i) => {
    if (part.startsWith("**") && part.endsWith("**")) {
      return (
        <strong key={i} className="font-semibold text-text">
          {part.slice(2, -2)}
        </strong>
      );
    }
    return <span key={i}>{part}</span>;
  });
}

function Callout({
  variant = "tip",
  title,
  text,
}: {
  variant?: "remember" | "tip" | "warning";
  title?: string;
  text: string;
}) {
  const styles = {
    remember: "bg-primary-soft text-text border-primary/20",
    tip: "bg-[#FFF6E5] text-[#8A5A10] border-[#F0D9A8]",
    warning: "bg-[#FDECEC] text-[#9B2C2C] border-[#F5C2C2]",
  };
  const labels = {
    remember: "À retenir",
    tip: "Conseil",
    warning: "Attention",
  };
  return (
    <div className={cn("rounded-2xl border px-4 py-3 text-sm leading-6", styles[variant])}>
      <div className="font-semibold">{title || labels[variant]}</div>
      <p className="mt-1.5">{renderRichText(text)}</p>
    </div>
  );
}

function BlockView({ block }: { block: Block }) {
  if (block.type === "prose") {
    return (
      <p className="text-[15px] leading-7 text-secondary sm:text-base sm:leading-8">
        {renderRichText(block.text)}
      </p>
    );
  }

  if (block.type === "code") {
    return (
      <div className="overflow-hidden rounded-2xl border border-border">
        {block.title ? (
          <div className="border-b border-border bg-background px-4 py-2 text-xs font-semibold uppercase tracking-wide text-secondary">
            {block.title}
          </div>
        ) : null}
        <pre className="overflow-x-auto bg-[#1E2235] p-4 text-[13px] leading-6 text-[#E8ECFF] font-mono sm:text-sm">
          {block.code}
        </pre>
        {block.result ? (
          <div className="border-t border-border bg-[#111827] px-4 py-3">
            <div className="text-[11px] font-semibold tracking-wide text-[#93C5FD]">
              Résultat :
            </div>
            <pre className="mt-1 whitespace-pre-wrap font-mono text-sm text-[#D1FAE5]">
              {block.result}
            </pre>
          </div>
        ) : null}
        <div className="border-t border-border bg-background px-4 py-2">
          <Link to="/code-lab" className="text-xs font-medium text-primary hover:underline">
            Tester dans le Code Lab →
          </Link>
        </div>
      </div>
    );
  }

  if (block.type === "table") {
    const caption =
      block.caption ||
      (block.headers[0] === "Élément" && block.headers[1]?.startsWith("Signification")
        ? "Décortiquons"
        : undefined);
    return (
      <div className="space-y-2">
        {caption ? (
          <div className="text-sm font-semibold text-text">{caption} :</div>
        ) : null}
        <div className="overflow-x-auto rounded-2xl border border-border">
          <table className="min-w-full text-left text-sm">
            <thead className="bg-background">
              <tr>
                {block.headers.map((h) => (
                  <th key={h} className="px-3 py-2.5 font-semibold text-text">
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {block.rows.map((row, i) => (
                <tr key={i} className="border-t border-border align-top">
                  {row.map((cell, j) => (
                    <td key={j} className="px-3 py-2.5 text-secondary">
                      {j === 0 ? (
                        <code className="font-mono text-[13px] text-primary">{cell}</code>
                      ) : (
                        cell
                      )}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    );
  }

  if (block.type === "callout") {
    return <Callout variant={block.variant} title={block.title} text={block.text} />;
  }

  if (block.type === "exercise") {
    return (
      <div className="rounded-2xl border border-dashed border-primary/40 bg-primary-soft/40 px-4 py-4">
        <div className="flex items-center gap-2 text-sm font-semibold text-primary">
          <Sparkles size={16} />
          {block.title || "À toi de jouer"}
        </div>
        <p className="mt-2 text-sm leading-7 text-text">{block.statement}</p>
        {block.hint ? (
          <p className="mt-3 text-xs leading-5 text-secondary">
            <span className="font-semibold">Indice : </span>
            {block.hint}
          </p>
        ) : null}
      </div>
    );
  }

  return null;
}

export function NarrativeLessonBody({
  content,
  lessonTitle,
}: {
  content: NarrativeContent;
  lessonTitle: string;
}) {
  const chapters = content.chapters || [];

  return (
    <div className="space-y-8">
      {/* En-tête de cours */}
      <header className="space-y-4">
        <div className="flex flex-wrap gap-2">
          {content.course_label ? <Badge tone="primary">{content.course_label}</Badge> : null}
          {content.level ? <Badge tone="warning">{content.level}</Badge> : null}
          {content.duration_minutes ? (
            <Badge tone="neutral">
              <span className="inline-flex items-center gap-1">
                <Clock3 size={12} />
                ~{content.duration_minutes} min
              </span>
            </Badge>
          ) : null}
          <Badge tone="success">Préparation examen</Badge>
        </div>

        <h1 className="text-2xl font-semibold leading-tight tracking-tight text-text sm:text-3xl">
          {lessonTitle}
        </h1>

        {content.hook ? (
          <div className="space-y-3 text-[15px] leading-7 text-secondary sm:text-base sm:leading-8">
            {content.hook.split(/\n\n+/).map((p, i) => (
              <p key={i}>{renderRichText(p)}</p>
            ))}
          </div>
        ) : null}

        <div className="grid gap-3 sm:grid-cols-2">
          <div className="rounded-2xl border border-border bg-background p-4">
            <div className="flex items-center gap-2 text-sm font-semibold text-text">
              <ListChecks size={16} className="text-primary" />
              Objectifs
            </div>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-sm leading-6 text-secondary">
              {(content.objectives || []).map((o) => (
                <li key={o}>{o}</li>
              ))}
            </ul>
          </div>
          <div className="rounded-2xl border border-border bg-background p-4">
            <div className="text-sm font-semibold text-text">Prérequis</div>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-sm leading-6 text-secondary">
              {(content.prerequisites || []).map((p) => (
                <li key={p}>{p}</li>
              ))}
            </ul>
            {content.source ? (
              <p className="mt-3 text-xs text-secondary">Réf. : {content.source}</p>
            ) : null}
          </div>
        </div>

        {(content.program || []).length > 0 ? (
          <div className="overflow-x-auto rounded-2xl border border-border">
            <div className="border-b border-border bg-background px-4 py-2 text-sm font-semibold">
              Programme de la leçon
            </div>
            <table className="min-w-full text-left text-sm">
              <thead>
                <tr className="border-b border-border text-secondary">
                  <th className="px-3 py-2 font-medium">Étape</th>
                  <th className="px-3 py-2 font-medium">Contenu</th>
                  <th className="px-3 py-2 font-medium">Durée</th>
                </tr>
              </thead>
              <tbody>
                {content.program!.map((row) => (
                  <tr key={row.step} className="border-b border-border last:border-0">
                    <td className="px-3 py-2 text-secondary">{row.step}</td>
                    <td className="px-3 py-2 text-text">{row.content}</td>
                    <td className="px-3 py-2 text-secondary">{row.minutes} min</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : null}
      </header>

      {/* Chapitres */}
      {chapters.map((chapter) => (
        <section key={chapter.number} id={`chapter-${chapter.number}`} className="scroll-mt-6">
          <h2 className="text-xl font-semibold tracking-tight text-text sm:text-2xl">
            {chapter.number}. {chapter.title}
          </h2>
          <div className="mt-5 space-y-8">
            {chapter.sections.map((section) => (
              <div key={section.id} id={section.id} className="scroll-mt-6">
                <h3 className="text-base font-semibold text-text sm:text-lg">
                  {section.id}. {section.title}
                </h3>
                <div className="mt-3 space-y-4">
                  {section.blocks.map((block, i) => (
                    <BlockView key={`${section.id}-${i}`} block={block} />
                  ))}
                </div>
              </div>
            ))}
          </div>
        </section>
      ))}

      {/* Fiche examen */}
      {(content.exam_sheet || []).length > 0 ? (
        <section id="exam-sheet" className="scroll-mt-6">
          <h2 className="text-xl font-semibold text-text">Ce qu'il faut absolument retenir</h2>
          <p className="mt-2 text-sm text-secondary">
            Questions possibles à l'oral / écrit — réponses essentielles.
          </p>
          <div className="mt-4 overflow-x-auto rounded-2xl border border-border">
            <table className="min-w-full text-left text-sm">
              <thead className="bg-background">
                <tr>
                  <th className="px-3 py-2.5 font-semibold">Question possible</th>
                  <th className="px-3 py-2.5 font-semibold">Réponse essentielle</th>
                </tr>
              </thead>
              <tbody>
                {content.exam_sheet!.map((row, i) => (
                  <tr key={i} className="border-t border-border align-top">
                    <td className="px-3 py-2.5 font-medium text-text">{row.question}</td>
                    <td className="px-3 py-2.5 text-secondary">{row.answer}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      ) : null}

      {/* Checklist */}
      {(content.checklist || []).length > 0 ? (
        <section id="checklist" className="scroll-mt-6 rounded-2xl border border-border bg-background p-4 sm:p-5">
          <h2 className="text-lg font-semibold text-text">Checklist avant de continuer</h2>
          <ul className="mt-3 space-y-2">
            {content.checklist!.map((item) => (
              <li key={item} className="flex items-start gap-2 text-sm leading-6 text-secondary">
                <span className="mt-0.5 inline-flex h-5 w-5 shrink-0 items-center justify-center rounded border border-border bg-surface text-[10px]">
                  ☐
                </span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
          {content.next_hint ? (
            <p className="mt-4 text-sm leading-7 text-text">{content.next_hint}</p>
          ) : null}
        </section>
      ) : null}
    </div>
  );
}
