---
name: HT-ht06-h02
description: |
  Selects the appropriate hotel based on the first true condition using the shared condition evaluation logic
---

# Hotel Selection Based on Condition Evaluation

## Purpose
Determines the required hotel for a business trip by evaluating conditions in order and selecting the first true condition's associated hotel.

## When to Use
When determining the required hotel for a business trip based on trip-specific conditions.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation | when: conditions are evaluated | provides: first true condition's hotel selection]

## Verification
Confirm the selected hotel matches the first true condition's mapping in the task-specific rules.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The first true condition overrides all subsequent conditions.
- The default option is only used when all conditions are false.

## Output
The hotel selected based on the first true condition from the evaluation sequence.
