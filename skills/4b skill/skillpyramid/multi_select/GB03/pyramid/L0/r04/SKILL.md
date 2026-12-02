---
name: multi-select-gb03-r04
description: |
  Skill: Gift Packing for Birthday and Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday and Courier Delivery

**Applicability:**
- **c** (Birthday card): Required when `birthday` is true.
- **f** (Extra cushioning pad): Required when `gift_wrap` is true.
- **e** (Decorative ribbon): Required when `courier` is true.

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - If `birthday` is true, **pack c**.
   - If `gift_wrap` is true, **pack f**.
   - If `courier` is true, **pack e**.
2. **Seal** the box only after all required items are packed once (no duplicates, no extras).
3. **Do not** pack items like `a` (Tea), `b` (Cookies), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by other attributes (not observed in this instance).

**Unresolved Uncertainty:**
- The inclusion of `a` (Tea) or `b` (Cookies) is not determined by the given attributes in this trajectory. These items may be required in other contexts (e.g., non-birthday orders) but are not confirmed here.
- The role of `x` (Brand sticker) and `y` (Coaster) remains unclear; they are not required in this case but may be needed in other scenarios.

**Evidence:**
- **R04**: Failed task due to missing `c` (Birthday card) despite `birthday` = true and `gift_wrap` = true. The sealed box contained `a`, `b`, and `f` but lacked `c`, indicating `c` is required for birthdays. The presence of `f` (gift wrap) was correct, but `e` (decorative ribbon) was missing, suggesting it is required for courier delivery.
```
