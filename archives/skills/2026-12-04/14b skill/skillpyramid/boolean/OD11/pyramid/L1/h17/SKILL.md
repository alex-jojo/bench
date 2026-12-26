---
name: OD-od11-h17
description: |
  **Skill for Instance H17** with reusable subtotal check
---

# Skill for Instance H17

## Purpose
Determine if "CNY 20 off" promotion applies by checking merchandise subtotal threshold via reusable operation

## When to Use
When evaluating promotion eligibility for orders where merchandise subtotal (d) is the primary condition

## Inputs / Expected Context
- Order details including merchandise subtotal (d)
- Promotion conditions hierarchy
- Reuse reference to [check-merchandise-subtotal-for-cny20-off]

## Workflow
1. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating "CNY 20 off" condition | provides: boolean result for d ≥ CNY 200]
2. If the subtotal check returns true and no higher-priority conditions (a, b, etc.) are met, apply "CNY 20 off" promotion
3. Verify no conflicting conditions (e.g., a, b, c, e, f) are true in the current order context

## Verification
Confirm the reusable subtotal check correctly identifies d ≥ CNY 200 and that no higher-priority conditions override this promotion

## Constraints / Guardrails
- This check only applies to the "CNY 20 off" promotion
- Must be evaluated in the correct condition order as per task definition
- Does not consider other factors like membership status, order channel, or weekend placement

## Output
"CNY 20 off" promotion label if subtotal check passes and no higher-priority conditions are met
