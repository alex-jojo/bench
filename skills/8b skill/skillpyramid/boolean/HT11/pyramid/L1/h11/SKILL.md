---
name: HT-ht11-h11
description: |
  Selects a hotel based on trip conditions using the condition evaluation order
---

# Hotel Selection with Condition Evaluation

## Purpose
Selects the appropriate hotel by evaluating trip conditions in a predefined order.

## When to Use
When determining hotel selection for a trip with conditions a, b, c, d, e, f, and the evaluation order is critical to the decision.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Reuse of condition evaluation order logic

## Workflow
[reuse skill: condition-evaluation-order | when: evaluating conditions a, b, c | provides: strict evaluation order]
1. Use the condition-evaluation-order skill to determine the evaluation sequence for conditions a, b, and c.
2. Evaluate the conditions in the specified order (a → b → c).
3. If condition `a` (meeting before 09:00) is true, select the corresponding hotel.
4. If `a` is false, check condition `b` (train intercity arrival).
5. If `b` is true, select the hotel associated with train arrivals.
6. If `b` is false, check condition `c` (three consecutive nights).
7. If all three conditions are false, use the default hotel selection.

## Verification
Confirm the hotel selection aligns with the first true condition in the evaluation sequence as dictated by the condition-evaluation-order skill.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order defined by condition-evaluation-order.
- No condition can override the evaluation sequence.
- Default selection only applies when all three conditions are false.

## Output
The hotel selected based on the first true condition in the evaluation sequence, using the shared condition evaluation order.
