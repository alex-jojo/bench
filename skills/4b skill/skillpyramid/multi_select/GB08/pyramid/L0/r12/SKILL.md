---
name: multi-select-gb08-r12
description: |
  Provisional Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
# Provisional Skill: Gift Packing for First Order with Gift Wrap

## Applicability
- **a (Tea)**: Required when `first_order` is true (as per this profile).
- **b (Cookies)**: Required when `first_order` is true (as per this profile).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (as per this profile).
- **c (Birthday card)**: Not required when `birthday` is false.
- **f (Extra cushioning pad)**: Not required when `courier` is false.
- **x (Brand sticker)**: Not required when `member` is false.
- **y (Coaster)**: Not required when `courier` is false.

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, and `e` if the order has `first_order: true` and `gift_wrap: true`.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `a` and `b` may depend on additional unobserved attributes (e.g., order item specifics not captured in the provided attributes).
- The policy does not specify whether `first_order` requires multiple items beyond `a` and `b`.

## Evidence
- **R12**: With `first_order: true` and `gift_wrap: true`, the box includes `a`, `e`, and `b` (rewarded steps for first packs of these items). No other items were packed, and the sealed box matched the required conditions.
- **Ruled Out**: `c`, `f`, `x`, and `y` are not included in the box, consistent with `birthday: false`, `courier: false`, and `member: false`.
```
