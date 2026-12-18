---
name: ht-ht05-h07
description: |
  Selects Yunbo Hotel when the lead guest arrives via train (**b**) and check-in occurs at or after 22:00 (**d**).
---

# HT-ht05-h07: Train Arrival with Late Check-In

## Purpose
Selects Yunbo Hotel when the lead guest arrives via train (**b**) and check-in occurs at or after 22:00 (**d**).

## When to Use
When evaluating hotel selection for a trip where the lead guest arrives by train and check-in is at or after 22:00.

## Inputs / Expected Context
- The lead guest's intercity travel method (train or other).
- Check-in date and time.
- Default hotel option (e.g., Qinglan Hotel).

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: sequential condition checking]

1. Evaluate conditions a-f using the shared process.
2. If **b** and **d** are both true, select Yunbo Hotel.
3. If no conditions are met, use the default hotel (e.g., Qinglan Hotel).

## Verification
Confirm that **b** and **d** being true results in Yunbo Hotel selection, while other conditions are ignored per the evaluation order.

## Constraints / Guardrails
- Prioritizes **b** (train arrival) over **d** (arrival time) due to condition order.
- Ensures **Yunbo Hotel** is only selected when **b** and **d** are true, aligning with the shared process.

## Output
Yunbo Hotel when **b** and **d** are true; otherwise, follows the condition-evaluation-process result.
