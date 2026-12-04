---
name: od-od02-h07
description: |
  **Skill for Instance H07** with reused subtotal check
---

# Skill for Instance H07

## Purpose
Determine the correct promotion for a first-time member order via app, prioritizing "Double points" over conflicting promotions

## When to Use
When evaluating promotions for a first-time order (a = true) by a "Member" (b = true) placed via app (c = true)

## Inputs / Expected Context
- Customer order data with facts a, b, c, d, e, f
- Access to promotion evaluation context
- [reuse skill: check-subtotal-for-cny20-off | when: validating subtotal threshold | provides: subtotal threshold check]

## Workflow
1. Confirm a (first order) and b (member) are both true
2. [reuse skill: check-subtotal-for-cny20-off | when: validating subtotal threshold | provides: subtotal threshold check]
3. If d (subtotal ≥ CNY 200) is true, "CNY 20 off" would normally apply but is overridden by a+b
4. Prioritize "Double points" promotion when a and b are true
5. Verify no conflicting conditions (e.g., e or f) override this logic

## Verification
Confirm a and b are true, validate reuse reference output matches d status, and ensure "Double points" is selected over conflicting promotions

## Constraints / Guardrails
- Only applies to first-time member orders (a+b)
- Overrides "Free shipping" when a+b are true
- Does not consider e or f for promotion selection in this case

## Output
"Double points" promotion applied for first-time member orders via app
