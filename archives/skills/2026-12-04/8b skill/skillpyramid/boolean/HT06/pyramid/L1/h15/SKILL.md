---
name: HT-ht06-h15
description: |
  Selects Qinglan Hotel when the lead guest arrives via high-speed train (condition `b = true`), leveraging shared condition evaluation logic.
---

# Hotel Selection for High-Speed Train Arrival

## Purpose
Selects Qinglan Hotel when the lead guest arrives via high-speed train (condition `b = true`), leveraging shared condition evaluation logic.

## When to Use
When determining the required hotel for a business trip where the lead guest's intercity leg is a high-speed train.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation | when: `b = true` | provides: hotel selection based on first true condition]
If the first true condition is `b`, return Qinglan Hotel. Otherwise, follow the default selection from condition-evaluation.

## Verification
Confirm the selected hotel matches the condition-evaluation result when `b = true` is the first true condition.

## Constraints / Guardrails
- Only applies when `b = true` is the first true condition
- Relies on condition-evaluation's strict order (a → b → c → d → e → f)

## Output
Qinglan Hotel when `b = true` is the first true condition; otherwise, result from condition-evaluation
