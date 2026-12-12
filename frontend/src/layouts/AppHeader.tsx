import { Menu } from "lucide-react";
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
  const firstName = user?.first_name || user?.full_name?.split(" ")[0] || "toi";

  return (
    <header className="mb-2 flex items-start gap-3 sm:mb-4">
      {onMenuClick ? (
        <button
          type="button"
          onClick={onMenuClick}
          className="mt-0.5 shrink-0 rounded-xl border border-border bg-surface p-2.5 text-secondary touch-manipulation md:hidden"
          aria-label="Ouvrir le menu"
        >
          <Menu size={20} />
        </button>
      ) : null}
      <div className="min-w-0 flex-1">
        <h1 className="text-xl font-semibold tracking-tight text-text sm:text-2xl">
          {title || <>Bonjour {firstName}</>}
        </h1>
        {subtitle ? (
          <p className="mt-1 line-clamp-2 text-sm leading-5 text-secondary">{subtitle}</p>
        ) : !title ? (
          <p className="mt-1 text-sm text-secondary">Prêt à progresser vers l'examen Flutter ?</p>
        ) : null}
      </div>
    </header>
  );
}
