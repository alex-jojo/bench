---
name: od-od10-h08
description: |
  Apply "No promotion" when conditions a, b, and c are all false using sequential evaluation
---

# Apply No Promotion for Default Case

## Purpose
Determine the promotion when conditions a, b, and c are all false by leveraging sequential condition evaluation.

## When to Use
When evaluating promotions and all of a, b, and c are false (customer has prior orders, is a member, and ordered via website).

## Inputs / Expected Context
- Facts a (first order?), b (member status), and c (ordered via app)
- Default promotion "No promotion"

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: a, b, c are all false | provides: condition evaluation]
Trigger sequential condition evaluation with conditions a, b, c and default promotion "No promotion". The shared skill handles ordered condition checking and fallback logic.

## Verification
Confirm "No promotion" is applied when a, b, and c are false through the shared evaluation process.

## Constraints / Guardrails
- Requires explicit evaluation of a, b, and c in order
- Must use the shared sequential evaluation skill for condition logic
- Default must be specified for this condition combination

## Output
"No promotion" when conditions a, b, and c are all false
