---
name: HT-ht06-h03
description: |
  **Provisional Skill for This Instance** with fallback to Qinglan Hotel when all conditions are false
---

# Provisional Hotel Selection Based on Meeting Time

## Purpose
Select Songting Hotel if the lead guest's first meeting after check-in starts strictly before 09:00 (a = true). Fall back to Qinglan Hotel when all conditions (a, c, d, b, e, f) are false.

## When to Use
When evaluating hotel selection for a business trip itinerary where the lead guest's first meeting after check-in starts before 09:00, or when all evaluation conditions are false.

## Inputs / Expected Context
- Scheduled check-in date and meeting time
- Evaluation of conditions a, c, d, b, e, f
- No other hotel selection rules have been triggered

## Workflow
1. Confirm if condition a (meeting starts strictly before 09:00) is true
2. If a = true, select **Songting Hotel**
3. If a = false, proceed to evaluate subsequent conditions (c, d, b, e, f)
4. If all conditions (a, c, d, b, e, f) are explicitly false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel selection]

## Verification
- Confirm a = true for Songting Hotel selection
- Verify all six conditions (a, c, d, b, e, f) are explicitly evaluated as false before falling back to Qinglan Hotel
- Ensure no higher-priority conditions override the fallback mechanism

## Constraints / Guardrails
- Only applies when a = false and no other conditions are triggered
- Cannot override explicit condition matches from earlier in the evaluation sequence
- Default fallback only activates after all conditions are explicitly evaluated

## Output
Songting Hotel (if a = true) or Qinglan Hotel (if all conditions are false)
