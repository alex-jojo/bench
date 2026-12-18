---
name: HT-ht02-h17
description: |
  Selects hotel based on condition evaluation priority with train arrival exclusions
---

# Hotel Selection for Condition b (Train Arrival)

## Purpose
Selects the appropriate hotel based on condition evaluation priority, with specific handling for train arrival scenarios.

## When to Use
- When evaluating hotel selection for trips with train intercity leg (condition b)
- When avoiding Songting Hotel in train arrival scenarios

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition order evaluation | provides: priority-based selection]
2. If priority is "b", return "Yunbo Hotel" (excludes Songting for train arrivals)
3. If priority is "c", return "Hechuan Hotel" (specialized for three-night stays)
4. If priority is "default", return "Qinglan Hotel" (fallback option)

## Verification
- Confirm priority-based selection follows a → b → c → default order
- Validate Songting Hotel exclusion when priority is "b"
- Ensure hotel selection matches specified mappings for each priority

## Constraints / Guardrails
- Strict adherence to condition evaluation order from condition-evaluation-priority
- Explicit exclusion of Songting Hotel for "b" priority
- No overrides to priority sequence or hotel mappings

## Output
Hotel selection based on condition evaluation priority with train arrival exclusions
