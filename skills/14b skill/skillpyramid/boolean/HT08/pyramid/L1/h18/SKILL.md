---
name: HT-ht08-h18
description: |
  **Skill for Future Cases with Reused Condition Checks**
---

# Hotel Selection for Late Arrival with 2-Night Stay
## Purpose
Determine hotel selection for trips where the lead guest arrives late (d = true), has a 2-night stay (c = false), and no intercity train travel (b = false), using shared atomic condition checks.

## When to Use
When evaluating hotel selection for trips with late arrival (d = true), 2-night stays (c = false), and no train travel (b = false), while ensuring conditions a, d, c, and b are evaluated via shared checks.

## Inputs / Expected Context
- Scheduled check-in date and time
- Hotel arrival date and time
- Check-in and check-out dates
- Travel mode (intercity)
- Lead guest's travel history
- Meeting start time on the morning after check-in
- Total number of travelers
- Condition identifiers: a, d, c, b

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluate condition a | provides: boolean for early meeting]
2. [reuse skill: atomic-condition-check | when: evaluate condition d | provides: boolean for late arrival]
3. [reuse skill: atomic-condition-check | when: evaluate condition c | provides: boolean for 3+ nights]
4. [reuse skill: atomic-condition-check | when: evaluate condition b | provides: boolean for train arrival]
5. If all of d = true, c = false, and b = false, **do not select Qinglan Hotel**.
6. If condition a is true (meeting before 09:00), apply additional prioritization rules for hotels.
7. Default to Hechuan Hotel if no conditions apply.

## Verification
- Confirm conditions a, d, c, and b are evaluated via atomic-condition-check.
- Validate that Qinglan Hotel is excluded when d = true, c = false, and b = false.

## Constraints / Guardrails
- Only applies to trips with d = true and c = false.
- Does not consider condition e (first visit) or f (group size) explicitly in this version.

## Output
Hotel selection recommendation based on d, c, b, and a conditions, with Qinglan Hotel excluded under specific criteria.
