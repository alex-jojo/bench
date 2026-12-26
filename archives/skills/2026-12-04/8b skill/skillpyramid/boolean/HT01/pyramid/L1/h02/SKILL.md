---
name: HT-ht01-h02
description: |
  Hotel selection when all conditions (a-f) are false
---

# Hotel Selection Default Rule

## Purpose
Selects the default hotel when all conditions (a-f) evaluate to false. Delegates condition evaluation to a shared priority framework.

## When to Use
- When no conditions (a-f) are met
- When default hotel selection is required
- When trip details don't trigger any priority conditions

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: condition prioritization needed | provides: a > b > c > d evaluation]
1. Evaluate all conditions using the shared priority framework
2. If any condition is true, use its mapped hotel
3. If all conditions are false, select the default hotel

## Verification
- Confirm default selection when all conditions fail
- Validate that condition evaluation follows a > b > c > d order
- Ensure hotel selection aligns with shared framework outputs

## Constraints / Guardrails
- Must rely on shared condition evaluation framework
- Cannot override condition mappings in dependent skills
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Hotel name based on first true condition or default
