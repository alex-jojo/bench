---
name: HT-ht12-h04
description: |
  Select hotel based on condition a evaluation via shared logic
---

# Select Hotel Based on Early Meeting Condition

## Purpose
Determine hotel selection by evaluating condition a (early meeting time) through the shared condition evaluation framework.

## When to Use
When processing a business trip itinerary where the first meeting after check-in occurs before 09:00, requiring hotel selection based on condition a.

## Inputs / Expected Context
- A business trip itinerary with:
  - First meeting time after check-in (to evaluate condition a)
  - Lead guest's final intercity transportation details
  - Booking duration
  - Hotel arrival time
  - First visit status
  - Number of travelers

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: evaluating hotel selection | provides: hotel selection based on condition evaluation]
2. Return the hotel selected by the shared evaluation process.

## Verification
- Confirm the shared evaluation process checks condition a first.
- Ensure Qinglan Hotel is selected when condition a is true.
- Validate the default hotel (Qinglan Hotel) is used only when all conditions are false.

## Constraints / Guardrails
- Must use the shared evaluation process exclusively for hotel selection.
- Cannot override the shared logic for condition a evaluation.
- The default hotel is only applied when no conditions are met.

## Output
The selected hotel name (Qinglan Hotel if condition a is true, or another hotel based on the shared evaluation process).
