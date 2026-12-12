import { Bell, Menu, Moon, Search, Sun } from "lucide-react";
import { useState } from "react";
import { useAuth } from "@/features/auth/AuthContext";

export function AppHeader({
  title,
  subtitle,
  onMenuClick,
}: {
  title?: string;
  subtitle?: string;
  onMenuClick?: () => void;
}) {
  const { user } = useAuth();
  const [darkHint, setDarkHint] = useState(false);
  const firstName = user?.first_name || user?.full_name?.split(" ")[0] || "toi";

  return (
    <header className="mb-6 flex flex-wrap items-center justify-between gap-4">
      <div className="flex min-w-0 items-start gap-3">
        {onMenuClick ? (
          <button
            type="button"
            onClick={onMenuClick}
            className="mt-1 rounded-xl border border-border bg-surface p-2 text-secondary md:hidden"
            aria-label="Ouvrir le menu"
          >
            <Menu size={18} />
          </button>
        ) : null}
        <div className="min-w-0">
          <h1 className="truncate text-2xl font-semibold tracking-tight text-text">
            {title || (
              <>
                Bonjour {firstName}! <span aria-hidden>👋</span>
              </>
            )}
          </h1>
          <p className="mt-1 text-sm text-secondary">
            {subtitle || "Prêt à progresser vers l'examen Flutter ?"}
          </p>
        </div>
      </div>

      <div className="flex w-full items-center gap-3 sm:w-auto">
        <label className="relative hidden min-w-[240px] flex-1 md:block lg:min-w-[280px]">
          <Search size={16} className="absolute top-1/2 left-3 -translate-y-1/2 text-secondary" />
          <input
            className="w-full rounded-2xl border border-border bg-surface py-2.5 pr-3 pl-9 text-sm outline-none ring-primary focus:ring-2"
            placeholder="Rechercher une leçon, un concept..."
          />
        </label>
        <button
          type="button"
          className="relative rounded-2xl border border-border bg-surface p-2.5 text-secondary"
          aria-label="Notifications"
        >
          <Bell size={18} />
          <span className="absolute -top-1 -right-1 flex h-5 min-w-5 items-center justify-center rounded-full bg-error px-1 text-[10px] font-semibold text-white">
            3
          </span>
        </button>
        <button
          type="button"
          onClick={() => setDarkHint((v) => !v)}
          className="rounded-2xl border border-border bg-surface p-2.5 text-secondary"
          aria-label="Basculer le thème"
          title={darkHint ? "Mode sombre prévu bientôt" : "Mode clair actif"}
        >
          {darkHint ? <Moon size={18} /> : <Sun size={18} />}
        </button>
      </div>
    </header>
  );
}
