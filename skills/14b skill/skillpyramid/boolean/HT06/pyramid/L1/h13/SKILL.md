---
name: HT-ht06-h13
description: |
  **Skill for Instance H13 with Default Hotel Fallback Reference**
---

# Hotel Selection for Instance H13

## Purpose
Determine the correct hotel for a business trip based on specific condition evaluations, with a fallback to Qinglan Hotel when all conditions are false.

## When to Use
When evaluating the hotel selection for a trip where conditions b (train arrival) and e (first visit) are true, but other conditions (a, c, d, f) may vary.

## Inputs / Expected Context
- Evaluation of conditions a (early meeting), b (train arrival), c (≥3 nights), d (arrival after 22:00), e (first visit), and f (group size ≥2)
- Observation that conditions b and e are true in this instance

## Workflow
1. Evaluate condition a (early meeting). If true, apply the corresponding hotel rule.
2. If a is false, evaluate condition b AND e (train arrival + first visit). If true, apply the corresponding hotel rule (Songting Hotel).
3. If b AND e is false, evaluate condition d AND f (arrival after 22:00 + group size ≥2). If true, apply the corresponding hotel rule.
4. If all conditions a, b, c, d, e, and f are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel selection].

## Verification
- Confirm that condition b AND e was evaluated first and triggered in this instance.
- Ensure that the fallback to Qinglan Hotel is only used when all conditions are explicitly false.

## Constraints / Guardrails
- Condition evaluation order must follow the specified sequence (a → b AND e → d AND f).
- The fallback to Qinglan Hotel is only applicable when all conditions are false, not as a secondary option.

## Output
Songting Hotel (based on condition b AND e being true in this instance)
