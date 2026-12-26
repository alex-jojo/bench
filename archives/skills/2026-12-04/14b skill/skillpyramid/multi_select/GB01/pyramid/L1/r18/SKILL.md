---
name: multi-select-gb01-r18
description: |
  Gift-Packing Skill for Profile-13 with core rule delegation
---

# Gift-Packing Skill for Profile-13

## Purpose
Pack gift items for Profile-13 while delegating core attribute-based inclusions to shared rules

## When to Use
Used for gift-packing tasks where:
- Order slip includes `birthday`, `gift_wrap`, and `courier` attributes
- Profile-specific rules for additional items (a, b) apply

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, and `courier` attributes
- Shelf items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)
- Access to profile-specific rules for a and b

## Workflow
1. [reuse skill: core-packing-rules | when: birthday, gift_wrap, or courier attributes are true | provides: pack c, e, f as needed]
2. Pack `a` (Tea) and `b` (Cookies) based on other attributes (e.g., `first_order` or `gift_wrap`)
3. Seal the box only when all required items are present exactly once

## Verification
- Confirm presence of item `c` when `birthday` is true (via core rules)
- Confirm presence of item `e` when `gift_wrap` is true (via core rules)
- Confirm presence of item `f` when `courier` is true (via core rules)
- Verify `a` and `b` are packed according to profile-specific rules
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Core rules for c, e, f must be used as delegate
- Profile-specific rules for a and b remain unchanged
- Task failure may still occur if profile-specific rules are incomplete

## Output
Gift box containing:
- Exactly one unit each of required items c, e, and f (when applicable) via core rules
- Additional items a and b as determined by profile-specific rules
