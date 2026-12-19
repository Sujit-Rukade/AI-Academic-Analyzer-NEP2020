export const NEP_VERTICAL_RULES = [
  {
    vertical: 'STEM and Innovation',
    keywords: [
      'data structures',
      'algorithms',
      'programming',
      'c programming',
      'physics',
      'electronics',
      'mechanics',
      'network',
      'circuit',
      'quantum',
      'calculus',
      'algebra',
      'engineering',
      'lab',
    ],
  },
  {
    vertical: 'Multidisciplinary and Holistic Education',
    keywords: [
      'language',
      'german',
      'human values',
      'professional development',
      'career readiness',
      'community engagement',
      'project',
      'seminar',
    ],
  },
  {
    vertical: 'Skill Development and Employability',
    keywords: [
      'skill',
      'practical',
      'oral',
      'project',
      'workshop',
      'industry',
      'career',
      'development',
    ],
  },
]

export function normalizeCourseLabel(courseName = '') {
  return String(courseName)
    .replace(/\((theory|practical|skill)\)/gi, '')
    .replace(/\s+/g, ' ')
    .trim()
}

export function mapToNepVertical(courseName = '') {
  const clean = normalizeCourseLabel(courseName).toLowerCase()
  for (const rule of NEP_VERTICAL_RULES) {
    if (rule.keywords.some((keyword) => clean.includes(keyword))) {
      return rule.vertical
    }
  }
  return 'Other / General'
}
