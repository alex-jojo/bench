---
name: multi-select-gb12-r09
description: |
  Skill: Gift Packing for Courier Delivery with No Gift Wrap
---

```markdown
### Skill: Gift Packing for Courier Delivery with No Gift Wrap

**Applicability:**
- **a (Tea):** Required when `courier` is true.
- **b (Cookies):** Required when `courier` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **y (Coaster):** Not required when `gift_wrap` is false.
- **c (Birthday card):** Not required (birthday is false).
- **d (Tasting sample):** Not required (no attribute links).
- **e (Decorative ribbon):** Not required (gift_wrap is false).
- **x (Brand sticker):** Not required (no attribute links).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `f` if `courier` is true.
2. **Do not pack** `y` if `gift_wrap` is false.
3. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- Items `c`, `d`, `e`, and `x` are not determined by the given trajectory. Their inclusion may depend on unobserved attributes or store-specific rules not captured here. For example, `x` (Brand sticker) might be required for member status, but this is not confirmed by the provided data.

**Evidence:**
- **Trajectory R09:** When `courier` is true and `gift_wrap` is false, `a`, `b`, `f` are packed, and `y` is incorrectly included, leading to a failed task. This confirms that `y` is unneeded under these conditions.
- **Policy:** Items are required based on at most two attributes. `a`, `b`, and `f` align with `courier` (true), while `y` is excluded due to `gift_wrap` (false).
```
