---
name: HT-ht03-h02
description: |
  Maps condition **d** (arrival ≥ 22:00 on check-in date) to **Yunbo Hotel** using shared condition evaluation logic.
---

# Hotel Selection for Late Arrival (Condition d)

## Purpose
Select **Yunbo Hotel** when the hotel arrival is at or after 22:00 on the check-in date (condition **d** is true), using the shared condition evaluation framework.

## When to Use
When the lead guest arrives at or after 22:00 on the check-in date (condition **d**) and no earlier condition (a-f) has been triggered.

## Inputs / Expected Context
- Business trip itinerary with arrival time on check-in date
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)
- [reuse skill: condition-evaluation-for-hotel-selection | when: condition evaluation needed | provides: hotel selection based on first true condition]

## Workflow
1. Delegate to [reuse skill: condition-evaluation-for-hotel-selection | when: condition evaluation needed | provides: hotel selection based on first true condition]
2. If condition **d** (arrival ≥ 22:00 on check-in date) is the first true condition, return **Yunbo Hotel** as the result.

## Verification
- Confirm that condition **d** was evaluated in sequence with a-f
- Verify that **Yunbo Hotel** was selected specifically when **d** was the first true condition
- Ensure no prior condition (a-c, e-f) was true in this case

## Constraints / Guardrails
- Must use shared condition-evaluation-for-hotel-selection logic
- Only applies when **d** is the first true condition
- Arrival time must be interpreted in local destination time

## Output
**Yunbo Hotel** when condition **d** is true and no earlier condition applies
