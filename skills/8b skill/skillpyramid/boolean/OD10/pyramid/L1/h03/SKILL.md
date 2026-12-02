---
name: od-od10-h03
description: |
  Apply "CNY 20 off" promotion when customer has no prior orders (a) and is a member (b)
---

# Apply "CNY 20 off" Promotion for New Members

## Purpose
Apply the "CNY 20 off" promotion when a customer has no prior orders (a) and is a member (b).

## When to Use
When evaluating promotions for customers with no prior orders (a) and membership status (b).

## Inputs / Expected Context
- Customer has no prior orders (a)
- Customer is a member (b)
- Promotion conditions are evaluated in sequence
- Default promotion is "No promotion"

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are evaluated in order | provides: first true condition's promotion]
2. Define conditions:
   - Condition 1: a (no prior orders) AND b (member)
   - Condition 2: (unrelated condition)
   - Condition 3: (unrelated condition)
3. Set default promotion to "No promotion"
4. The evaluate-conditions-sequentially skill will apply "CNY 20 off" if Condition 1 is true, otherwise check subsequent conditions or use default

## Verification
- Confirm "CNY 20 off" is applied when both a and b are true
- Validate default promotion is used when all conditions fail

## Constraints / Guardrails
- Requires explicit condition ordering
- Conditions must map to unique promotions
- Default must be defined for all scenarios

## Output
Promotion label: "CNY 20 off" (if a and b are true), otherwise subsequent conditions or default
