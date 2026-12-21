export function normalizeLabel(value: string): string {
  if (typeof value !== "string" || value.trim().length === 0) {
    throw new Error("Input string must not be empty or whitespace-only.");
  }
  return value.trim();
}
