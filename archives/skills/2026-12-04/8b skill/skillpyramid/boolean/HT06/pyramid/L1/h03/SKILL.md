---
name: HT-ht06-h03
description: |
  Selects the appropriate hotel based on the first true condition using the condition-evaluation skill.
---

# HT-ht06-h03

## Purpose
Selects the appropriate hotel based on the first true condition using the condition-evaluation skill.

## When to Use
When determining the required hotel for a business trip based on trip-specific conditions.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: any condition is true | provides: hotel selection based on first true condition]
2. Return the hotel selected by the condition-evaluation skill.

## Verification
Confirm the selected hotel matches the first true condition's mapping in the task-specific rules.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The first true condition overrides all subsequent conditions.
- The default option is only used when all conditions are false.

## Output
The hotel selected based on the first true condition from the evaluation sequence.
