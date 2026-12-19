import { describe, expect, it } from 'vitest'
import { mapToNepVertical, normalizeCourseLabel } from '../lib/nep'

describe('NEP course mapping', () => {
  it('removes course-type suffixes and repeated whitespace', () => {
    expect(normalizeCourseLabel('Compiler   Design (Theory)')).toBe('Compiler Design')
  })

  it('maps technical courses to STEM and Innovation', () => {
    expect(mapToNepVertical('Data Structures and Algorithms')).toBe('STEM and Innovation')
  })

  it('maps unmatched courses to Other / General', () => {
    expect(mapToNepVertical('Completely Unmapped Course')).toBe('Other / General')
  })
})
