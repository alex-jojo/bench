---
name: multi-select-gb11-r19
description: |
  Skill: Gift Packing Policy for Profile-14
---

```markdown
### Skill: Gift Packing Policy for Profile-14

**Applicability:**
- **a (Tea):** Required if `first_order` is true.
- **b (Cookies):** Required if `gift_wrap` is true.
- **c (Birthday card):** Required if `birthday` is true.
- **d (Tasting sample):** Required if `gift_wrap` is true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Not required under current attributes (untested possibility).

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - If `first_order` is true, pack **a**.
   - If `gift_wrap` is true, pack **b**, **d**, and **e**.
   - If `birthday` is true, pack **c**.
2. **Seal** the box only when it contains exactly one unit of each required item and no extras. Do not pack unneeded items (e.g., **y**).

**Unresolved Uncertainty:**
- **y (Coaster):** The episode includes a pack of **y** with a reward of 0, indicating it is unneeded. However, this is a single example and does not confirm a general rule. **y** may be required in other scenarios not tested here.

**Evidence:**
- **R19:** The box included **b**, **e**, **a**, **d**, and **y**. **y** was unneeded (reward 0), and the sealed box had an extra item, leading to `task_success: false`. This rules out **y** as required under the current attributes.
- **c (Birthday card):** Not packed when `birthday` is false, confirming it is only required if `birthday` is true.
```
