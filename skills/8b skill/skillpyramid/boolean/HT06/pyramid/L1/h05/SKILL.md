---
name: HT-ht06-h05
description: |
  Selects Yunbo Hotel when condition `a` (meeting before 09:00) is true, using a shared condition evaluation skill
---

# Hotel Selection for Condition a

## Purpose
Selects Yunbo Hotel when condition `a` (meeting before 09:00) is true, using a shared condition evaluation skill.

## When to Use
When evaluating a business trip itinerary where condition `a` is met, and the first true condition requires selecting Yunbo Hotel.

## Inputs / Expected Context
- Trip itinerary with condition facts (a, b, c, d, e, f)
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation | when: conditions are evaluated | provides: first true condition's hotel]
If condition `a` is true, the shared condition-evaluation skill returns Yunbo Hotel as the selected option.

## Verification
Confirm that when `a` is true, the condition-evaluation skill correctly returns Yunbo Hotel.

## Constraints / Guardrails
- Relies on the shared condition-evaluation skill for ordered condition checking.
- Assumes condition `a` is the first true condition in the evaluation sequence for this instance.

## Output
Yunbo Hotel, selected when condition `a` (meeting before 09:00) is the first true condition.
