---
name: multi-select-gb01-r20
description: |
  Provisional Skill: Gift Box Packing Rules
---

```markdown
# Provisional Skill: Gift Box Packing Rules

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **c (Birthday card)**: Not required when `birthday` is false (evidence rules this out in this case).
- **d (Tasting sample)**: Untested; may or may not be required based on unobserved attributes.
- **e (Decorative ribbon)**: Untested; may or may not be required based on unobserved attributes.
- **x (Brand sticker)**: Untested; may or may not be required based on unobserved attributes.
- **y (Coaster)**: Untested; may or may not be required based on unobserved attributes.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` based on the order attributes `first_order` and `courier`.
2. **Seal** the box only after confirming it contains exactly one unit of each required item.

## Unresolved Uncertainty
- The inclusion of `d`, `e`, `x`, and `y` remains unconfirmed. These items may depend on attributes not explicitly tested in this trajectory (e.g., `member`, `gift_wrap`, or combinations of attributes).
- The requirement for `a` and `b` could also depend on `gift_wrap` or `birthday`, but no evidence supports this in this case.

## Cited Evidence
- **Trajectory R20 (Step 3)**: `a`, `b`, and `f` were packed and sealed when `first_order` was true and `courier` was true. This confirms the inclusion of these items under these conditions. 
- **Trajectory R20 (Step 4)**: The sealed box contained only `a`, `b`, and `f`, ruling out the necessity of other items in this profile.
```
