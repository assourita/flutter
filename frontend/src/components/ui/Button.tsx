import type { ButtonHTMLAttributes } from "react";
import { cn } from "@/utils/cn";

type Variant = "primary" | "secondary" | "ghost" | "danger" | "soft";

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: Variant;
  size?: "sm" | "md" | "lg";
}

const variants: Record<Variant, string> = {
  primary: "bg-primary text-white hover:bg-primary-dark shadow-sm",
  secondary: "bg-white text-text border border-border hover:bg-background",
  ghost: "bg-transparent text-secondary hover:bg-white hover:text-text",
  danger: "bg-error text-white hover:opacity-90",
  soft: "bg-primary-soft text-primary hover:bg-[#E0E6FF]",
};

const sizes = {
  sm: "rounded-lg px-3 py-2 text-xs",
  md: "rounded-xl px-4 py-2.5 text-sm",
  lg: "rounded-2xl px-5 py-3 text-sm",
};

export function Button({
  className,
  variant = "primary",
  size = "md",
  ...props
}: ButtonProps) {
  return (
    <button
      className={cn(
        "inline-flex items-center justify-center gap-2 font-medium transition disabled:cursor-not-allowed disabled:opacity-60",
        variants[variant],
        sizes[size],
        className,
      )}
      {...props}
    />
  );
}
