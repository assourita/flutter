import { NavLink, Link } from "react-router-dom";
import {
  BookOpen,
  Brain,
  Code2,
  ClipboardList,
  Gauge,
  LayoutDashboard,
  LineChart,
  Settings,
  Sparkles,
  Trophy,
} from "lucide-react";
import { useAuth } from "@/features/auth/AuthContext";
import { cn } from "@/utils/cn";

const mainLinks = [
  { to: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { to: "/courses", label: "Mes cours", icon: BookOpen },
  { to: "/teacher", label: "Professeur IA", icon: Brain },
  { to: "/code-lab", label: "Code Lab", icon: Code2 },
  { to: "/exercises", label: "Exercices", icon: ClipboardList },
  { to: "/quizzes", label: "Quiz", icon: Sparkles },
  { to: "/exams", label: "Examens blancs", icon: Gauge },
  { to: "/progress", label: "Progression", icon: LineChart },
  { to: "/settings", label: "Paramètres", icon: Settings },
];

export function AppSidebar({ onNavigate }: { onNavigate?: () => void }) {
  const { user } = useAuth();
  const initials =
    `${user?.first_name?.[0] || ""}${user?.last_name?.[0] || ""}`.toUpperCase() ||
    user?.username?.slice(0, 2).toUpperCase() ||
    "FL";

  return (
    <aside className="flex h-full w-full flex-col bg-sidebar px-4 py-5 text-white md:w-[268px]">
      <div className="mb-7 px-2">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-primary text-sm font-bold">
            FL
          </div>
          <div>
            <div className="text-[15px] font-semibold leading-tight">Flutter Learning Studio</div>
            <div className="mt-0.5 text-[11px] text-white/55">Apprendre • Pratiquer • Réussir</div>
          </div>
        </div>
      </div>

      <nav className="flex flex-1 flex-col gap-1 overflow-y-auto pr-1">
        {mainLinks.map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            onClick={onNavigate}
            className={({ isActive }) =>
              cn(
                "flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium text-white/65 transition hover:bg-white/8 hover:text-white",
                isActive && "bg-primary text-white shadow-[0_8px_20px_rgba(82,102,213,0.35)]",
              )
            }
          >
            <Icon size={18} />
            {label}
          </NavLink>
        ))}
      </nav>

      <div className="mt-4 space-y-4">
        <div className="rounded-2xl bg-sidebar-soft p-4">
          <div className="flex items-start gap-3">
            <div className="rounded-xl bg-warning/20 p-2 text-warning">
              <Trophy size={18} />
            </div>
            <div>
              <div className="text-sm font-semibold">Objectif examen Flutter</div>
              <div className="mt-1 text-xs leading-5 text-white/60">Échéance : 14 décembre 2026</div>
            </div>
          </div>
          <Link
            to="/courses"
            onClick={onNavigate}
            className="mt-4 inline-flex w-full items-center justify-center rounded-xl bg-primary px-3 py-2 text-xs font-semibold text-white"
          >
            Voir mon parcours
          </Link>
        </div>

        <div className="flex items-center gap-3 rounded-2xl bg-white/5 px-3 py-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-full bg-primary/30 text-sm font-semibold">
            {initials}
          </div>
          <div className="min-w-0">
            <div className="truncate text-sm font-medium">{user?.full_name || "Apprenant"}</div>
            <div className="text-xs text-white/50">Étudiant · Dart & Flutter</div>
          </div>
        </div>
      </div>
    </aside>
  );
}
