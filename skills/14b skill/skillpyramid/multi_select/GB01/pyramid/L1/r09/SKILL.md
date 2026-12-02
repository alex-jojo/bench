---
name: multi-select-gb01-r09
description: |
  Gift-Packing Skill for Profile-12 with core rule delegation
---

# Gift-Packing Skill for Profile-12

## Purpose
Pack profile-specific items (a, b) and delegate standard attribute-based inclusions (c, e, f) to core rules.

## When to Use
Used for gift-packing when:
- `first_order` is true
- `gift_wrap` is true
- Profile-specific item inclusion required

## Inputs / Expected Context
- Order slip with `first_order`, `gift_wrap` attributes
- Access to shelf items a, b
- Delegation to [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes present | provides: standard item inclusions]

## Workflow
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes present | provides: standard item inclusions]
2. Pack **b (Cookies)** and **a (Tea)** when `first_order` is true and `gift_wrap` is true
3. Seal the box after adding exactly one unit of each required item

## Verification
- Confirm presence of item c when `birthday` is true (via core rules)
- Confirm presence of item e when `gift_wrap` is true (via core rules)
- Confirm presence of item f when `courier` is true (via core rules)
- Confirm presence of items a and b when `first_order` and `gift_wrap` are true
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Only handles items a, b
- Relies on core-packing-rules for c, e, f inclusions
- Must be used with explicit attribute checks for delegation
- No conflicting item inclusions with core rules

## Output
Exactly one unit each of required items a, b (when applicable) and standard items c, e, f (when applicable) added to the gift box
