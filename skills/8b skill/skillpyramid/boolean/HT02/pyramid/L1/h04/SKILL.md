---
name: hotel-selection-based-on-condition-evaluation
description: |
  Selects the appropriate hotel by leveraging a shared condition evaluation skill to determine which condition (a, b, c, or default) applies, then applies task-specific hotel mappings.
---

# Hotel Selection Based on Condition Evaluation

## Purpose
Selects the appropriate hotel by leveraging a shared condition evaluation skill to determine which condition (a, b, c, or default) applies, then applies task-specific hotel mappings.

## When to Use
- When hotel selection depends on trip conditions
- When condition evaluation order (a → b → c → default) is standardized

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false
- Hotel mapping rules for conditions a, b, c

## Workflow
1. [reuse skill: condition-evaluation-priority | when: evaluating condition order | provides: first true condition]
2. Based on the returned condition (a, b, c, or default):
   - If condition a: Select hotel not associated with Qinglan Hotel
   - If condition b: Apply train-arrival-specific hotel mapping
   - If condition c: Choose hotel for three-night stays
   - If default: Use fallback hotel selection

## Verification
- Confirm the shared skill returns the correct first true condition
- Validate hotel selection matches the condition's mapped option

## Constraints / Guardrails
- Relies on the shared skill's strict condition order (a → b → c → default)
- Hotel mappings remain task-specific and are not defined in this skill
- Avoids assuming direct one-to-one condition-to-hotel mappings without evidence

## Output
Hotel selection based on condition evaluation results
