---
name: HT-ht11-h10
description: |
  Selects Hechuan Hotel when conditions c and e are true, using standardized condition evaluation order
---

# Hotel Selection for Hechuan Hotel

## Purpose
Selects Hechuan Hotel when specific trip conditions are met, following the standardized condition evaluation sequence.

## When to Use
When evaluating hotel options for a trip where conditions c (three consecutive nights) and e (first visit) are true, and the condition evaluation order applies.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Reuse of condition evaluation order from condition-evaluation-order

## Workflow
[reuse skill: condition-evaluation-order | when: condition checks | provides: a→b→c sequence]
1. Verify conditions a, b, and c using the standardized evaluation order
2. If condition `c` (three consecutive nights) is true and condition `e` (first visit) is true:
   - Select **Hechuan Hotel** as the correct option
3. If conditions c and e are true but other conditions override, follow the evaluation sequence

## Verification
Confirm Hechuan Hotel is selected only when both c and e are true, and the evaluation sequence correctly prioritizes conditions.

## Constraints / Guardrails
- Must use the standardized condition evaluation order from condition-evaluation-order
- Conditions c and e must both be true for Hechuan Hotel selection
- No overrides allowed to the a→b→c evaluation sequence

## Output
Hechuan Hotel selection based on conditions c and e being true within the standardized evaluation sequence
