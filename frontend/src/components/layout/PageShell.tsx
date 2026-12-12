import type { HTMLAttributes, ReactNode } from "react";
import { cn } from "@/utils/cn";

/** Conteneur de page : scroll naturel sur mobile, split plein écran dès lg. */
export function PageShell({
  className,
  children,
  ...props
}: HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn(
        "animate-fade-up flex min-h-0 flex-col gap-4",
        "lg:h-[calc(100dvh-2.5rem)] lg:overflow-hidden",
        className,
      )}
      {...props}
    >
      {children}
    </div>
  );
}

/** Grille 2 colonnes desktop ; empile et scrolle sur mobile. */
export function PageSplit({
  className,
  children,
  sidebar,
}: {
  className?: string;
  sidebar?: ReactNode;
  children: ReactNode;
}) {
  return (
    <div
      className={cn(
        "grid min-h-0 flex-1 gap-4",
        "lg:grid-cols-[minmax(200px,240px)_minmax(0,1fr)]",
        className,
      )}
    >
      {sidebar ? (
        <aside className="hidden min-h-0 flex-col gap-3 overflow-hidden lg:flex">
          {sidebar}
        </aside>
      ) : null}
      <div className="flex min-h-0 min-w-0 flex-col gap-4 lg:overflow-hidden">
        {children}
      </div>
    </div>
  );
}

/** Filtres horizontaux scrollables (mobile). */
export function MobileFilterBar({
  className,
  children,
}: {
  className?: string;
  children: ReactNode;
}) {
  return (
    <div
      className={cn(
        "flex gap-2 overflow-x-auto pb-1 lg:hidden [-ms-overflow-style:none] [scrollbar-width:none] [&::-webkit-scrollbar]:hidden",
        className,
      )}
    >
      {children}
    </div>
  );
}

export function FilterChip({
  active,
  onClick,
  children,
}: {
  active?: boolean;
  onClick?: () => void;
  children: ReactNode;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={cn(
        "shrink-0 rounded-full px-3 py-1.5 text-sm transition",
        active
          ? "bg-primary text-white"
          : "border border-border bg-surface text-secondary",
      )}
    >
      {children}
    </button>
  );
}
