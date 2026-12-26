---
name: multi-select-gb05-r08
description: |
  Gift-Packing Skill for Profile-28 with conditional item inclusion
---

# Gift-Packing Skill for Profile-28

## Purpose
Pack items based on profile-specific rules and reuse standard conditional logic for gift items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad).

## When to Use
During gift box packing for Profile-28 when order attributes may require items d, b, e, f, or a.

## Inputs / Expected Context
- Order attributes: `first_order`, `gift_wrap`, `courier`
- Shelf items: d (Tasting sample), b (Cookies), a (Tea)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: gift_wrap/courier attributes are present | provides: inclusion of c, e, f]
2. If `first_order` is true and `gift_wrap` is true, pack items d (Tasting sample) and b (Cookies)
3. If `first_order` is true, pack item a (Tea)
4. Seal the box after all required items are added

## Verification
- Confirm that items d and b are present only when `first_order` and `gift_wrap` are both true
- Confirm that item a is present only when `first_order` is true
- Confirm that items c, e, and f are included via the conditional-gift-item-inclusion skill according to their attribute conditions

## Constraints / Guardrails
- This rule is derived from a single successful attempt (R08)
- No other trajectories are available to confirm consistency
- The conditional-gift-item-inclusion skill handles c, e, and f based on birthday, gift_wrap, and courier attributes

## Output
A gift box containing items d, b, a (based on first_order/gift_wrap) and c, e, f (based on birthday/gift_wrap/courier) as required by Profile-28 rules
