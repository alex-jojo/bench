---
name: ht-ht09-h14
description: |
  Excludes Yunbo Hotel from consideration when condition a is true, using shared condition evaluation logic.
---

## Purpose
Excludes Yunbo Hotel from consideration when condition a (meeting before 09:00) is true, using shared condition evaluation logic.

## When to Use
When evaluating hotel selection and condition a (meeting before 09:00) is true.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c are evaluated | provides: hotel selection based on first true condition]
2. If condition `a` is true, exclude Yunbo Hotel from the selection.
3. If condition `a` is false, proceed with the hotel selected by the shared logic.

## Verification
Confirm the selected hotel is not Yunbo Hotel when condition a is true. Validate that the shared logic handles other conditions correctly.

## Constraints / Guardrails
- Only applicable when condition a is true.
- Relies on the shared logic for condition evaluation order and default selection.
- Does not override other conditions (b or c) if they are true.

## Output
The hotel selected based on the first true condition (excluding Yunbo Hotel when condition a is true).
