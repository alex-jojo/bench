---
name: multi-select-gb01-r01
description: |
  Gift-Packing Skill (Instance: profile-18) with core rule delegation
---

# Gift-Packing Skill (Instance: profile-18)

## Purpose
Pack items based on member status, courier delivery, and profile-specific rules while delegating standard attribute-based inclusions to core rules.

## When to Use
Used for gift-box assembly when:
- Order slip specifies `member`, `courier`, and `first_order` attributes
- Profile-specific rules apply for items a (Tea) and b (Cookies)

## Inputs / Expected Context
- Order slip with `member`, `courier`, and `first_order` attributes
- Shelf access to items a, b, f
- Delegation to core-packing-rules for items c, e, f

## Workflow
1. Pack **b (Cookies)** if `member` is true
2. Pack **a (Tea)** if `member` is true or `first_order` is false (uncertain)
3. [reuse skill: core-packing-rules | when: order attributes present | provides: packs c, e, f based on birthday/gift_wrap/courier]

## Verification
- Confirm presence of item b when `member` is true
- Confirm presence of item a when `member` is true or `first_order` is false
- Verify core-packing-rules correctly adds:
  - c (Birthday card) if `birthday` is true
  - e (Decorative ribbon) if `gift_wrap` is true
  - f (Extra cushioning pad) if `courier` is true

## Constraints / Guardrails
- Only handles items a, b, and delegates c, e, f to core rules
- Does not validate or modify items d, x, y
- Must be used with explicit order attribute context

## Output
- One unit of b (Cookies) if `member` is true
- One unit of a (Tea) if `member` is true or `first_order` is false
- Items c, e, f added by core-packing-rules based on order attributes
