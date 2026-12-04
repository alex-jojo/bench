---
name: od-od02-h04
description: |
  Skill for Future Cases with Subtotal Check Reuse
---

# Skill for Future Cases

## Purpose
Determine the correct promotion for an order when all six facts (a–f) are false, using reusable subtotal validation

## When to Use
When evaluating promotion eligibility for orders where all six facts (a–f) are false

## Inputs / Expected Context
- Order facts (a–f) with all values explicitly false
- Access to the `check-subtotal-for-cny20-off` skill for reusable validation

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: evaluating "CNY 20 off" eligibility | provides: boolean for subtotal threshold]
2. Confirm all six facts (a–f) are false through explicit observation
3. Verify no conditions are satisfied by checking each of the three promotion conditions (using fact combinations)
4. If all conditions are false, apply the default promotion "No promotion"
5. Ensure consistency with the rule that "CNY 20 off" is invalid when all conditions fail

## Verification
- Confirm reuse of `check-subtotal-for-cny20-off` returns false for this case
- Validate that all six facts are explicitly false in the context
- Ensure the conclusion matches the rule that "No promotion" is applied when all conditions fail

## Constraints / Guardrails
- Only applicable when all six facts are explicitly false
- Must not assume any condition is met unless validated
- Always prioritize the default promotion when no conditions are satisfied

## Output
"Default promotion" ("No promotion") applied when all six facts are false and no conditions are satisfied
