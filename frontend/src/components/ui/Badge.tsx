import type { HTMLAttributes } from "react";
import { cn } from "@/utils/cn";

export function Badge({
  className,
  tone = "primary",
  ...props
}: HTMLAttributes<HTMLSpanElement> & {
  tone?: "primary" | "success" | "warning" | "neutral" | "error";
}) {
  const tones = {
    primary: "bg-primary-soft text-primary",
    success: "bg-[#E8F8F1] text-success",
    warning: "bg-[#FFF6E5] text-[#B57A1A]",
    neutral: "bg-[#F1F3F8] text-secondary",
    error: "bg-[#FDECEC] text-error",
  };

  return (
    <span
      className={cn(
        "inline-flex items-center rounded-full px-2.5 py-1 text-xs font-medium",
        tones[tone],
        className,
      )}
      {...props}
    />
  );
}
