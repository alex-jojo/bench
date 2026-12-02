---
name: core-packing-rules
description: |
  Shared packing rules for birthday, gift-wrap, and courier attributes
---

# Core Packing Rules for Gift Box Assembly

## Purpose
Automatically include birthday card (c), decorative ribbon (e), and extra cushioning (f) based on order attributes.

## When to Use
Always used as a delegate skill in gift-packing workflows when:
- `birthday` is true
- `gift_wrap` is true
- `courier` is true

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, and `courier` attributes
- Access to shelf items c, e, f

## Workflow
1. Pack **c (Birthday card)** if `birthday` is true
2. Pack **e (Decorative ribbon)** if `gift_wrap` is true
3. Pack **f (Extra cushioning pad)** if `courier` is true

## Verification
- Confirm presence of item c when `birthday` is true
- Confirm presence of item e when `gift_wrap` is true
- Confirm presence of item f when `courier` is true
- Ensure no extra copies of these items are added

## Constraints / Guardrails
- Only handles items c, e, f
- Does not modify or validate other items
- Must be used as a delegate skill in combination with profile-specific rules

## Output
Exactly one unit each of required items c, e, and f (when applicable) added to the gift box
