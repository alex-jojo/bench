---
name: HT-ht07-h11
description: |
  **Skill for Future Cases:**
---

# Hotel Selection with Priority to Late Arrival

## Purpose
Select the appropriate hotel when conditions b (train arrival), c (three-night stay), and d (late-night arrival) are all true, with priority to condition d.

## When to Use
Triggered when:
- Lead guest arrives after 22:00 on check-in date (d = true)
- Stay includes at least three consecutive nights (c = true)
- Intercity leg is a train (b = true)

## Inputs / Expected Context
- Evaluation status of conditions a, b, c, d
- Hotel selection process has evaluated conditions in order
- No higher-priority conditions (e, f) are true

## Workflow
1. Confirm conditions b, c, and d are all true
2. Apply condition d (late-night arrival) as the priority selection criterion
3. [reuse skill: default-hotel-selection | when: all conditions a, b, c are false | provides: fallback to Qinglan Hotel]
4. If d is true, select the hotel associated with d (e.g., Songting Hotel)
5. If d is false, evaluate other conditions in order

## Verification
Check that condition d takes precedence over b and c in the selection process when all three are true.

## Constraints / Guardrails
- Only applies when conditions b, c, and d are all true
- Does not override condition d's priority if it is true
- Requires explicit confirmation of d's truth value before applying

## Output
Hotel selection based on condition d's priority when b, c, and d are all true; otherwise, fallback to default-hotel-selection if no conditions apply.
