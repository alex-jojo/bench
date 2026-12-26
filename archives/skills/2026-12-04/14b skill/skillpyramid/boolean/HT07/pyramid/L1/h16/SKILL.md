---
name: ht-ht07-h16
description: |
  Select Qinglan Hotel when condition c (three consecutive nights) is true, otherwise delegate to default hotel selection.
---

# Hotel Selection for Three-Night Stays

## Purpose
Select Qinglan Hotel for stays with three consecutive nights (condition c) and fall back to the default selection rule when conditions a, b, and c are all false.

## When to Use
Triggered when evaluating hotel selection for a business trip itinerary where the stay includes three consecutive nights (condition c) or when conditions a, b, and c are all false.

## Inputs / Expected Context
- Evaluation status of condition c (three consecutive nights)
- Hotel selection process in the ordered condition evaluation sequence
- Availability of all four hotels within budget

## Workflow
1. Check if condition c (three consecutive nights) is true
2. If true, select Qinglan Hotel directly
3. If false, [reuse skill: default-hotel-selection | when: conditions a, b, and c are all false | provides: fallback to Qinglan Hotel]
4. Verify no higher-priority conditions (d, e, f) have been evaluated as true

## Verification
- Confirm condition c status before applying selection
- Ensure default rule is only applied when conditions a, b, and c are explicitly false
- Validate that Qinglan Hotel is selected for three-night stays

## Constraints / Guardrails
- Only applies to condition c evaluation
- Does not override conditions d, e, or f if they are true
- Requires explicit confirmation of condition c status

## Output
Qinglan Hotel selection when condition c is true, or fallback to Qinglan Hotel via default rule when conditions a, b, and c are all false.
