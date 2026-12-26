---
name: HT-ht06-h10
description: |
  **Provisional Skill for Instance H10 with Default Fallback Reference**
---

**Provisional Skill for Instance H10**  
- **Observation**: When the lead guest arrives **at or after 22:00 on the check-in date** (condition `d`), **Qinglan Hotel** is selected.  
- **Supporting Evidence**: In H10, arrival at 00:20 the next day (i.e., **after 22:00 on the check-in date**) triggered `d = true`, aligning with the correct submission of Qinglan Hotel.  
- **Untested Possibilities**: Other conditions (e.g., `b` for train travel or `e` for first-time visits) may map to different hotels but were not triggered here.  
- **Instance-Specific Guidance**: Prioritize condition `d` (arrival time ≥ 22:00) for hotel selection when applicable. Default options remain untested in this case.

# Hotel Selection for H10 with Fallback Reference

## Purpose
Select Qinglan Hotel when condition `d` is true, with a fallback to the default hotel selection mechanism if all conditions are false

## When to Use
When evaluating hotel selection for H10, specifically when condition `d` (arrival time ≥ 22:00 on check-in date) is true, or when all conditions (a, c, d, b, e, f) are false

## Inputs / Expected Context
- Evaluation of condition `d` (arrival time ≥ 22:00 on check-in date)
- Explicit determination of all six conditions (a, c, d, b, e, f) as false (if applicable)

## Workflow
1. Confirm condition `d` is true (arrival at or after 22:00 on check-in date)
2. Select Qinglan Hotel
3. If all six conditions (a, c, d, b, e, f) are explicitly false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel selection]

## Verification
- Confirm condition `d` was evaluated as true in H10
- Ensure no conflicting conditions (a, c, b, e, f) were triggered in the evaluation sequence
- Validate that the fallback to Qinglan Hotel via default skill is only used when all conditions are explicitly false

## Constraints / Guardrails
- Only applicable for H10-specific context
- Cannot override condition `d` if it is true
- Default fallback only activates when all conditions are explicitly false

## Output
Qinglan Hotel (when condition `d` is true) or fallback hotel selection (when all conditions are false)
