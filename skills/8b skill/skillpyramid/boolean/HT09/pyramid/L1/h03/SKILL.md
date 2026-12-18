---
name: HT-ht09-h03
description: |
  Evaluates trip conditions to select a hotel using shared condition-checking logic.
---

# Hotel Selection Based on Trip Conditions

## Purpose
Selects a hotel by evaluating trip conditions using a shared condition-checking mechanism.

## When to Use
When determining a hotel for a business trip with conditions a, b, c, and a default option.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel options: ["Songting Hotel", "Yunbo Hotel", "Hechuan Hotel", "Qinglan Hotel"]
- Default hotel selection logic

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c | provides: hotel selection based on first true condition]
2. Use the output from the selector to finalize the hotel choice.

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic.

## Constraints / Guardrails
- Must use the shared condition-to-hotel-selector for condition evaluation.
- Hotel options must align with the provided list.
- Default logic is only used when all conditions are false.

## Output
The hotel selected based on the first true condition or default logic.
