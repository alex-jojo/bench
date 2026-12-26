---
name: HT-ht07-h19
description: |
  **Skill Induction for Instance H19** with default fallback via shared part
---

# Hotel Selection Rule for Instance H19

## Purpose
Select Hechuan Hotel when condition a is true; fall back to Qinglan Hotel via shared default-hotel-selection when conditions a, b, and c are all false.

## When to Use
Triggered when evaluating hotel selection for instance H19, prioritizing condition a first.

## Inputs / Expected Context
- Evaluation status of conditions a, b, and c
- Observations about meeting time, arrival method, and stay duration
- Context that conditions e and f are false for this instance

## Workflow
1. Confirm condition a is true (meeting starts before 09:00 on the day after check-in)
2. If a is true, select **Hechuan Hotel** immediately
3. If a is false, check if conditions b and c are also false
4. If all three conditions (a, b, c) are false, [reuse skill: default-hotel-selection | when: all three conditions are false | provides: Qinglan Hotel selection]

## Verification
- For condition a: Ensure meeting time is strictly before 09:00 on the day after check-in
- For fallback: Confirm conditions a, b, and c are explicitly false before applying the default rule

## Constraints / Guardrails
- Only applies to instance H19 where conditions e and f are false
- Does not override condition d, e, or f if they are true
- Requires explicit confirmation that no higher-priority conditions (a, b, c) are met

## Output
- **Hechuan Hotel** if condition a is true
- **Qinglan Hotel** via default fallback if conditions a, b, and c are all false
