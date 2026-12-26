---
name: HT-ht09-h04
description: |
  **Skill Induction (H04):** Exclude Qinglan Hotel when the first true condition is e AND d (first visit + late arrival).
---

# Skill Induction (H04)

## Purpose
Apply hotel selection rule that excludes Qinglan Hotel when the shared condition evaluator identifies "e AND d" as the first true condition.

## When to Use
When the first true condition is "e AND d" (first visit to destination + arrival after 22:00 on check-in date).

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to conditions
- [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. If the first true condition is "e AND d" (first visit + arrival after 22:00), select a hotel that is **not Qinglan Hotel** (e.g., Songting, Yunbo, or Hechuan).
3. For other conditions, apply corresponding hotel selection rules (exact mapping requires further data).

## Verification
Confirm that Qinglan Hotel is excluded when the first true condition is "e AND d" and that the reuse reference correctly identifies the condition.

## Constraints / Guardrails
- Only applies when the first true condition is "e AND d"
- Does not handle other condition-to-hotel mappings explicitly
- Requires complete condition set (a-f) to be available

## Output
Hotel selection rule that excludes Qinglan Hotel when the first true condition is "e AND d"
