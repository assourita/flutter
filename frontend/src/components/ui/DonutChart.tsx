export function DonutChart({
  mastered,
  inProgress,
  toReview,
  size = 148,
}: {
  mastered: number;
  inProgress: number;
  toReview: number;
  size?: number;
}) {
  const total = Math.max(mastered + inProgress + toReview, 1);
  const m = (mastered / total) * 100;
  const i = (inProgress / total) * 100;
  const r = (toReview / total) * 100;
  const gradient = `conic-gradient(#5266D5 0 ${m}%, #8EA0F0 ${m}% ${m + i}%, #D7DDF5 ${m + i}% 100%)`;

  return (
    <div className="relative mx-auto" style={{ width: size, height: size }}>
      <div className="h-full w-full rounded-full" style={{ background: gradient }} />
      <div className="absolute inset-[18%] flex flex-col items-center justify-center rounded-full bg-white">
        <div className="text-2xl font-semibold text-text">{Math.round(m)}%</div>
        <div className="text-[11px] text-secondary">global</div>
      </div>
      {/* keep unused r referenced for clarity in future legend sync */}
      <span className="sr-only">{Math.round(r)}% à revoir</span>
    </div>
  );
}
