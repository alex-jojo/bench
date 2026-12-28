---
name: multi-select-gb01-r18
description: |
  Skill: Pack and Seal for Birthday with Gift Wrap and First Order
---

```markdown
### Skill: Pack and Seal for Birthday with Gift Wrap and First Order

**Applicability:**
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Required when `first_order` is true.
- **a, b, d, f, y**: Not required under these conditions.

**Packing and Sealing Procedure:**
1. **Pack** `c`, `e`, and `x` based on the order attributes.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The requirement for `first_order` could also involve `f (Extra cushioning pad)` instead of `x`, but the recorded example confirms `x` is needed for `first_order` when `gift_wrap` is true.

**Evidence:**
- **R18**: Failed to include `e` and `x` in the sealed box, leading to `task_success: false` despite packing `c`, `a`, and `b`. This indicates `e` and `x` are required for `gift_wrap` and `first_order`, respectively.
- **Rewards**: First packs of `c`, `a`, and `b` earned 1 point, but `e` and `x` were not packed, leading to an incomplete box.
```
