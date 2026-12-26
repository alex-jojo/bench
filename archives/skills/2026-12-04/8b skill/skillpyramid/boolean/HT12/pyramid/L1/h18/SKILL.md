---
name: HT-ht12-h18
description: |
  Hotel selection logic for trip conditions with condition evaluation order delegation
---

# Hotel Selection with Condition Evaluation

## Purpose
Select hotel based on trip conditions using standardized condition evaluation order

## When to Use
When determining hotel selection for a business trip with specific condition criteria

## Inputs / Expected Context
- Trip itinerary details including check-in date/time, meeting schedule, travel method, and group size
- Condition status for a (early meeting), b (train arrival), c (three nights), d (late arrival), e (first visit), f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: condition checking | provides: a→b→c priority]
2. Use the first true condition from step 1 to determine hotel selection:
   - If condition a is true: Select hotel associated with early morning meetings
   - If condition b is true: Select hotel for train-arriving guests
   - If condition c is true: Select hotel for extended stays
   - If all false: Use default hotel selection logic
3. Apply specific hotel mapping based on condition outcomes

## Verification
Confirm hotel selection aligns with the first true condition in the a→b→c priority sequence

## Constraints / Guardrails
- Strict adherence to a→b→c condition priority
- Does not include hotel-specific mappings
- Requires complete condition status inputs

## Output
Selected hotel name based on condition evaluation results
