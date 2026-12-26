---
name: HT-ht06-h20
description: |
  Selects Qinglan Hotel when specific conditions (a or d) are the first true conditions in the evaluation sequence
---

# Hotel Selection for Qinglan Hotel Scenario

## Purpose
Selects Qinglan Hotel when specific conditions (a or d) are the first true conditions in the evaluation sequence using the shared condition evaluation framework.

## When to Use
When evaluating a business trip itinerary where the lead guest's meeting starts before 09:00 on the day after check-in (condition `a = true`) or arrives at or after 22:00 on the check-in date (condition `d = true`), and these conditions are the first true in the evaluation order.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: conditions a-d are evaluated | provides: first true condition's hotel]
2. If the first true condition is `a` or `d`, return **Qinglan Hotel** as the selected option.

## Verification
Confirm the selected hotel matches the expected outcome when conditions `a` (meeting before 09:00) or `d` (arrival after 22:00) are the first true conditions in the evaluation sequence, as validated by the original observation.

## Constraints / Guardrails
- Relies on the shared condition evaluation sequence (a → b → c → d → e → f) from the `condition-evaluation` skill.
- Only applies when `a` or `d` is the first true condition in the evaluation order.

## Output
**Qinglan Hotel** when conditions `a` (meeting before 09:00) or `d` (arrival after 22:00) are the first true conditions in the evaluation sequence.
