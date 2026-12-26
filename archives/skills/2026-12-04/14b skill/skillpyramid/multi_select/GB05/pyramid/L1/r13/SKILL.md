---
name: multi-select-gb05-r13
description: |
  Profile-12 gift box packing with conditional item rules
---

# Profile-12 Gift Box Packing Logic

## Purpose
Determine gift box contents for profile-12 scenarios using standard gift item logic (delegated) and profile-specific rules for non-standard items.

## When to Use
During gift box packing for profile-12 when `gift_wrap: true` and `first_order: true` (as observed in R13).

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `courier`
- Shelf items: a (Tea), b (Cookies), d (Tasting sample)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes | provides: standard item inclusion logic]
2. Pack `d` (Tasting sample) if `gift_wrap` and `first_order` are both **true** (observed in R13).
3. Pack `a` (Tea) and `b` (Cookies) only if additional evidence confirms their inclusion under these conditions (currently unconfirmed).
4. Seal the box after all required items are added.

## Verification
- Confirm that items `c` (Birthday card), `e` (Decorative ribbon), and `f` (Extra cushioning pad) are included only when their respective attributes (`birthday`, `gift_wrap`, `courier`) are true (delegated to shared skill).
- Confirm that `d` is present only when `gift_wrap` and `first_order` are both true.
- Verify that `a` and `b` are not included unless confirmed by additional evidence.

## Constraints / Guardrails
- Delegates standard item logic to `conditional-gift-item-inclusion` (items c, e, f)
- Only handles profile-specific items a, b, d
- Cannot confirm rules for a/b without further trajectories
- Must be combined with other skills for complete packing logic

## Output
A gift box containing:
- Standard items (c, e, f) per attribute conditions (via `conditional-gift-item-inclusion`)
- `d` if `gift_wrap` and `first_order` are true
- `a`/`b` if additional evidence confirms their inclusion
