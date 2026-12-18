---
name: ht-ht09-h01
description: |
  Selects Qinglan Hotel when the lead guest's train arrival (`b = true`) is the first true condition in the evaluation sequence.
---

# Hotel Selection for Train Arrivals

## Purpose
Selects the Qinglan Hotel when the lead guest's train arrival (`b = true`) is the first true condition in the sequential evaluation process.

## When to Use
When the lead guest arrives via train (`b = true`) and this condition is the first true in the evaluation sequence.

## Inputs / Expected Context
- Conditions `a`, `b`, `c` (boolean flags)
- Reuse of shared condition evaluation logic from `condition-to-hotel-selector`

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: `b = true` | provides: sequential condition evaluation]
2. If the shared logic identifies `b` as the first true condition, select **Qinglan Hotel** as the result.

## Verification
Confirm that `b = true` (train arrival) triggers the Qinglan Hotel selection via the shared condition-checking workflow.

## Constraints / Guardrails
- Only applies when `b = true` and is the first true condition in the sequence.
- Requires pairing with the shared condition-to-hotel-selector logic for accurate results.

## Output
**Qinglan Hotel** when the lead guest's train arrival (`b = true`) is the first true condition.
