---
name: HT-ht06-h11
description: |
  **Skill:** Select Yunbo Hotel if the lead guest arrives after 22:00 on check-in (d), takes a train (b), and has a three-night stay (c). Falls back to Qinglan Hotel via reuse reference when all six conditions (a, c, d, b, e, f) are false.
---

# Hotel Selection for Train Travelers with Three-Night Stay

## Purpose
Select Yunbo Hotel for lead guests arriving after 22:00 on check-in who take a train and have a three-night stay. Use default fallback when all conditions are false.

## When to Use
When the lead guest:
- Arrives after 22:00 on check-in (d)
- Travels by train (b)
- Has a three-night stay (c)

## Inputs / Expected Context
- Evaluation of conditions (b, c, d) for train travel and three-night stay
- Determination that all six conditions (a, c, d, b, e, f) are false (via reuse reference)

## Workflow
1. Confirm conditions (b) train travel, (c) three-night stay, and (d) arrival ≥ 22:00
2. If all true, select **Yunbo Hotel**
3. If any condition is false, check if all six conditions (a, c, d, b, e, f) are false
4. If all six are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: fallback to Qinglan Hotel]

## Verification
- Confirm conditions (b, c, d) are explicitly evaluated
- Verify fallback to Qinglan Hotel only occurs when all six conditions are false

## Constraints / Guardrails
- Only applies to train travelers (b) with three-night stays (c)
- Default fallback only triggered when all six conditions are false
- Does not override earlier-triggered hotel selection rules

## Output
Yunbo Hotel (if conditions met) or Qinglan Hotel (via reuse reference when all conditions are false)
