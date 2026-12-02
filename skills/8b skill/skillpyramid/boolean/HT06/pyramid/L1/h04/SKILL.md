---
name: HT-ht06-h04
description: |
  Determines the required hotel using condition-evaluation for trip-specific logic
---

# Hotel Selection with Condition Evaluation

## Purpose
Selects the appropriate hotel by delegating condition evaluation to a shared atomic skill.

## When to Use
When determining the required hotel for a business trip with specific condition-based rules.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: condition check | provides: hotel selection]
2. Uses the first true condition's associated hotel from the shared evaluation logic.

## Verification
Confirm the selected hotel matches the condition-evaluation skill's output for the given facts.

## Constraints / Guardrails
- Relies on the condition-evaluation skill's strict condition order (a → b → c → d → e → f).
- Preserves task-specific hotel mappings while reusing shared condition evaluation.

## Output
The hotel selected based on the first true condition from the condition-evaluation skill's sequence.
