import { describe, it, expect } from 'vitest'
import { getDifficultyColor, getVerdictColor} from './utils'

describe('getDifficultyColor', () => {
  it('returns strong color classes for Easy', () => {
    expect(getDifficultyColor('Easy')).toContain('text-strong')
  })

  it('returns practice color classes for Medium', () => {
    expect(getDifficultyColor('Medium')).toContain('text-practice')
  })

  it('returns weak color classes for Hard', () => {
    expect(getDifficultyColor('Hard')).toContain('text-weak')
  })

  it('returns a muted fallback for an unrecognized difficulty', () => {
    expect(getDifficultyColor('Unknown')).toContain('text-muted')
  })
})

describe('getVerdictColor', () => {
  it('shows solved ratings in the strong color', () => {
    expect(getVerdictColor('Good')).toBe('text-strong')
    expect(getVerdictColor('Easy')).toBe('text-strong')
    expect(getVerdictColor('Accepted')).toBe('text-strong')
  })

  it('shows Hard in the practice color', () => {
    expect(getVerdictColor('Hard')).toBe('text-practice')
  })

  it('shows Again and old failures in the weak color', () => {
    expect(getVerdictColor('Again')).toBe('text-weak')
    expect(getVerdictColor('Wrong Answer')).toBe('text-weak')
  })

  it('mutes imported solutions', () => {
    expect(getVerdictColor('Imported')).toBe('text-muted')
  })
})