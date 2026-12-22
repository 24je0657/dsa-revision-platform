export function getDifficultyColor(difficulty: string) {
  if (difficulty === 'Easy') return 'text-strong border-strong/30 bg-strong/10'
  if (difficulty === 'Medium') return 'text-practice border-practice/30 bg-practice/10'
  if (difficulty === 'Hard') return 'text-weak border-weak/30 bg-weak/10'
  return 'text-muted border-white/10 bg-white/5'
}
export function getVerdictColor(verdict: string) {
  const v = verdict.toLowerCase()
  if (v === 'good' || v === 'easy' || v === 'accepted') return 'text-strong'
  if (v === 'hard') return 'text-practice'
  if (v === 'imported') return 'text-muted'
  return 'text-weak'
}