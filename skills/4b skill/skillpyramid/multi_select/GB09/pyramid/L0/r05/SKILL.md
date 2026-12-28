---
name: multi-select-gb09-r05
description: |
  Skill: Gift Packing for Birthday with Gift Wrap and Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday with Gift Wrap and Courier Delivery

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true (first successful pack earns 1 point).
- **b (Cookies):** Required when `gift_wrap` is true (first successful pack earns 1 point).
- **c (Birthday card):** Required when `birthday` is true (first successful pack earns 1 point).
- **f (Extra cushioning pad):** Required when `courier` is true (first successful pack earns 1 point).
- **x (Brand sticker):** Not required in this profile; packing it results in 0 points (evidence from R05).
- **d (Tasting sample), e (Decorative ribbon), y (Coaster):** Not required in this profile (no step labels or rewards).

**Packing and Sealing Procedure:**
1. Pack `a`, `b`, `c`, and `f` based on `gift_wrap`, `birthday`, and `courier` attributes.
2. Avoid packing `x`, `d`, `e`, or `y` unless explicitly required by other attributes (untested in this profile).
3. Seal only after confirming the box contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **x (Brand sticker):** May be required in other profiles (e.g., `member` true), but not in this case (`member` false). No evidence rules it out definitively.
- **y (Coaster):** Not packed in this profile, but its inclusion could depend on `gift_wrap` or `courier` in other scenarios (untested).
```
