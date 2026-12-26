---
name: OD-od11-h18
description: |
  **Skill for Future Cases with Reused Subtotal Check**
---

# Evaluate Double Points Promotion Eligibility

## Purpose
Determine if the "Double points" promotion applies when the customer is a Member (b), places the order via the App (c), and meets the merchandise subtotal threshold (d)

## When to Use
When assessing promotion eligibility for orders where the first condition (b AND c AND d) applies to the "Double points" promotion

## Inputs / Expected Context
- Customer membership status (b)
- Order placement channel (c)
- Merchandise subtotal value (d)
- Promotion condition hierarchy order

## Workflow
1. Verify if customer is a Member (b) and order was placed via the App (c)
2. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating d condition | provides: subtotal ≥ CNY 200]
3. If all three conditions (b, c, and d) are true, apply "Double points" promotion
4. If any condition fails, proceed to evaluate subsequent conditions in hierarchy

## Verification
Confirm that the reuse reference correctly returns the subtotal check result and that all conditions are evaluated in the specified order

## Constraints / Guardrails
- This skill assumes the correct order of condition evaluation as defined in the task
- The reuse reference only checks the subtotal threshold (d), not other promotion factors
- Must be used in conjunction with the full promotion evaluation hierarchy

## Output
"Double points" promotion label if all conditions are met, otherwise continue to next condition evaluation
