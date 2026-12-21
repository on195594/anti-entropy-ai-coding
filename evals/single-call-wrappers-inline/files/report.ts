interface User { name: string; email: string }
interface Order { amount: string; user: User }

function getUserName(u: User): string {
  return u.name;
}

function getUserEmail(u: User): string {
  return u.email;
}

function formatTotal(n: number): string {
  return n.toFixed(2);
}

function joinLines(lines: string[]): string {
  return lines.join("\n");
}

function parseAmount(raw: string): number {
  const n = Number(raw);
  if (!Number.isFinite(n) || n < 0) throw new Error(`invalid amount: ${raw}`);
  return n;
}

export function renderReport(orders: Order[]): string {
  const lines = orders.map((o) => `${getUserName(o.user)} <${getUserEmail(o.user)}>: ${formatTotal(parseAmount(o.amount))}`);
  return joinLines(lines);
}
