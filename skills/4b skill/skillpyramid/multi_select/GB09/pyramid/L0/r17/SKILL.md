---
name: multi-select-gb09-r17
description: |
  Skill: Gift Packing Based on Delivery and Wrapping Attributes
---

```markdown
### Skill: Gift Packing Based on Delivery and Wrapping Attributes

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **c (Birthday card):** Not required in this case; may depend on `birthday` attribute (unresolved).
- **d (Tasting sample):** Not required in this case; may depend on other attributes (unresolved).
- **e (Decorative ribbon):** Not required in this case; may depend on `gift_wrap` or `birthday` (unresolved).
- **x (Brand sticker):** Not required in this case; may depend on `member` or `first_order` (unresolved).
- **y (Coaster):** Not required in this case; may depend on `courier` or `gift_wrap` (unresolved).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `f` if `gift_wrap` is true and `courier` is true.
2. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of items **c, d, e, x, y** depends on attributes not explicitly tested in this trajectory. For example, `birthday` (false) may influence `c`, but no evidence confirms this. Similarly, `member` or `first_order` (both false) may affect other items, but their impact remains unverified.

**Cited Evidence:**
- **Trajectory R17:** Successful packing of `a`, `b`, and `f` when `gift_wrap` and `courier` are true. The sealed box contained exactly these items, confirming their inclusion under these conditions. No evidence supports the inclusion of other items in this profile.
```
