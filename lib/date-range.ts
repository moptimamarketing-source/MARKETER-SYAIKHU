export type RangeKey = "3d" | "7d" | "14d" | "30d" | "this_month" | "last_month" | "max";

export const RANGE_PRESETS: { key: RangeKey; label: string }[] = [
  { key: "3d", label: "3 hari" },
  { key: "7d", label: "7 hari" },
  { key: "14d", label: "14 hari" },
  { key: "30d", label: "30 hari" },
  { key: "this_month", label: "Bulan ini" },
  { key: "last_month", label: "Bulan lepas" },
  { key: "max", label: "Maksimum" },
];

export type ResolvedRange = {
  start: Date | null; // null = no lower bound (max / all time)
  end: Date; // exclusive upper bound
  label: string;
};

function startOfDay(d: Date) {
  const copy = new Date(d);
  copy.setHours(0, 0, 0, 0);
  return copy;
}

function daysAgo(n: number) {
  const d = new Date();
  d.setDate(d.getDate() - n);
  return startOfDay(d);
}

function startOfMonth(year: number, monthIndex0: number) {
  return new Date(year, monthIndex0, 1, 0, 0, 0, 0);
}

function endOfNow() {
  const d = new Date();
  d.setSeconds(59, 999);
  return d;
}

/** Last N calendar months, most recent first, as { key: "YYYY-MM", label: "Bulan Tahun" } */
export function recentMonths(count = 12): { key: string; label: string }[] {
  const now = new Date();
  const months: { key: string; label: string }[] = [];
  for (let i = 0; i < count; i++) {
    const d = new Date(now.getFullYear(), now.getMonth() - i, 1);
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}`;
    const label = d.toLocaleDateString("ms-MY", { month: "long", year: "numeric" });
    months.push({ key, label });
  }
  return months;
}

export function resolveRange(params: {
  range?: string;
  from?: string;
  to?: string;
  month?: string;
}): ResolvedRange {
  const { range, from, to, month } = params;

  if (month && /^\d{4}-\d{2}$/.test(month)) {
    const [y, m] = month.split("-").map(Number);
    const start = startOfMonth(y, m - 1);
    const end = startOfMonth(y, m); // exclusive, first day of next month
    const label = start.toLocaleDateString("ms-MY", { month: "long", year: "numeric" });
    return { start, end, label };
  }

  if (from || to) {
    const start = from ? startOfDay(new Date(from)) : null;
    const end = to ? new Date(new Date(to).setHours(23, 59, 59, 999)) : endOfNow();
    const label = `${from ?? "awal"} → ${to ?? "kini"}`;
    return { start, end, label };
  }

  const key = (range as RangeKey) || "7d";

  switch (key) {
    case "3d":
      return { start: daysAgo(3), end: endOfNow(), label: "3 hari lepas" };
    case "14d":
      return { start: daysAgo(14), end: endOfNow(), label: "14 hari lepas" };
    case "30d":
      return { start: daysAgo(30), end: endOfNow(), label: "30 hari lepas" };
    case "this_month": {
      const now = new Date();
      return {
        start: startOfMonth(now.getFullYear(), now.getMonth()),
        end: endOfNow(),
        label: "Bulan ini",
      };
    }
    case "last_month": {
      const now = new Date();
      const start = startOfMonth(now.getFullYear(), now.getMonth() - 1);
      const end = startOfMonth(now.getFullYear(), now.getMonth());
      return { start, end, label: "Bulan lepas" };
    }
    case "max":
      return { start: null, end: endOfNow(), label: "Sepanjang masa" };
    case "7d":
    default:
      return { start: daysAgo(7), end: endOfNow(), label: "7 hari lepas" };
  }
}
