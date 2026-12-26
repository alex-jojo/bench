---
name: HT-ht01-h04
description: |
  Selects Hechuan Hotel when condition a (meeting before 09:00 next day) is true
---

# Hotel Selection for Condition a

## Purpose
Selects Hechuan Hotel when condition a is met, using the shared condition evaluation framework.

## When to Use
- When condition a (meeting before 09:00 next day) is true
- As part of hotel selection workflow with prioritized condition checks

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition a is true | provides: priority-based hotel selection]
2. If condition a is the first true condition, return **Hechuan Hotel**
3. If no conditions are met, fall back to default selection

## Verification
- Confirm Hechuan Hotel is selected when condition a is true
- Validate default behavior when all conditions are false
- Ensure condition evaluation follows a > b > c > d priority

## Constraints / Guardrails
- Must use the shared condition evaluation framework
- Cannot override condition mappings in the shared skill
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- **Hechuan Hotel** when condition a is true
- Default hotel when all conditions are false
