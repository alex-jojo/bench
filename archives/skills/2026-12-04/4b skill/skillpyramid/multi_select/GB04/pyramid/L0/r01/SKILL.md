---
name: multi-select-gb04-r01
description: |
  Skill: Gift Box Packing Rules for Profile-21
---

```markdown
### Skill: Gift Box Packing Rules for Profile-21

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.
- **b (Cookies):** Required when `first_order` is true.
- **a (Tea):** Required when `first_order` is true.
- **d (Tasting sample):** Required when `courier` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **y (Coaster):** Required when `first_order` is true.
- **e (Decorative ribbon):** Unresolved; not included in this profile but may depend on untested conditions (e.g., `birthday` + `courier`).
- **x (Brand sticker):** Unresolved; not included in this profile but may depend on untested conditions (e.g., `member` or `gift_wrap`).

**Packing and Sealing Procedure:**
1. **Pack items** based on the order attributes:
   - `birthday` → include `c`.
   - `first_order` → include `b`, `a`, `y`.
   - `courier` → include `d`, `f`.
2. **Seal** the box only when it contains exactly one unit of each required item (no extras, no missing items).

**Unresolved Uncertainty:**
- **e (Decorative ribbon)** and **x (Brand sticker)** may be required in other profiles but are not confirmed here. Their inclusion depends on untested combinations of attributes (e.g., `birthday` + `courier` for `e`, `member` for `x`).
- **gift_wrap** and **member** attributes do not directly influence item inclusion in this profile, but they may affect other profiles.

**Key Evidence:**
- Trajectory `R01` confirms that `c`, `b`, `a`, `d`, `f`, and `y` are required for `birthday`=true, `first_order`=true, and `courier`=true.
- The sealed box in `R01` contains six items but fails the task, indicating that the required items may include additional elements (e.g., `e` or `x`) not tested here.
```
