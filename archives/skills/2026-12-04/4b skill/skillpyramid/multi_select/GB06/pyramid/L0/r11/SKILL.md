---
name: multi-select-gb06-r11
description: |
  Skill: Gift Packing Rules for Profile-18
---

```markdown
### Skill: Gift Packing Rules for Profile-18

**Applicability:**
- **y (Coaster):** Required if `courier` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Required if `member` is true.
- **b (Cookies):** Unresolved (packed in R11 but not required by attributes; may depend on untested factors).
- **a (Tea):** Unresolved (packed in R11 but not required by attributes; may depend on untested factors).
- **c (Birthday card):** Never required (birthday is false).
- **d (Tasting sample):** Never required (no attribute links).
- **e (Decorative ribbon):** Unresolved (packed in R11 but not required by attributes; may depend on untested factors).

**Packing & Sealing Procedure:**
1. Pack **y** if `courier` is true.
2. Pack **f** if `courier` is true.
3. Pack **x** if `member` is true.
4. Pack other items only if explicitly required by untested conditions (e.g., `gift_wrap` or `first_order`).
5. Seal only when the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **b, a, e:** Packed in R11 but not required by known attributes. These may depend on untested factors (e.g., `gift_wrap` or `first_order`) or store-specific policies not captured in the given attributes.
- **d:** Never required (no attribute links).

**Evidence:**
- In R11, **x** was missing from the sealed box despite `member` being true, leading to `task_success: false`. This confirms **x** is required when `member` is true.
- **y** and **f** were packed when `courier` was true, aligning with their inclusion conditions.
- **b, a, e** were packed but not required by attributes, indicating unresolved dependencies.
```
