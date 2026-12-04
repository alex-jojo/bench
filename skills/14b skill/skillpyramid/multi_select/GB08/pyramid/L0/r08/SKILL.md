---
name: multi-select-gb08-r08
description: |
  Gift Packing Skill (Provisional)
---

### Gift Packing Skill (Provisional)

**Applicability Rules:**

- **a (Tea):** Required when `first_order` is true and `member` is true.  
  *(Observed in R08: first_order=true, member=true → included.)*

- **b (Cookies):** Required when `first_order` is true and `member` is true.  
  *(Observed in R08: first_order=true, member=true → included.)*

- **f (Extra cushioning pad):** Required when `courier` is true.  
  *(Observed in R08: courier=true → included.)*

- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
  *(R08: gift_wrap=true, but e was not packed. Task failed, suggesting e was missing.)*

- **y (Coaster):** Never required.  
  *(R08: y was packed but earned 0 reward, indicating it was unneeded.)*

**Procedure:**

1. Pack **a (Tea)** and **b (Cookies)** if `first_order` and `member` are both true.  
2. Pack **f (Extra cushioning pad)** if `courier` is true.  
3. Pack **e (Decorative ribbon)** if `gift_wrap` is true.  
4. Do not pack **y (Coaster)**.  
5. Seal the box only when all required items are included and no unneeded items are present.  

**Unresolved Uncertainty:**  
- This rule is based on a single trajectory (R08). The absence of **e** in R08’s box may indicate it is required under `gift_wrap=true`, but this cannot be confirmed without additional examples. Similarly, other attributes (e.g., `birthday`) are not tested here.  
- No evidence yet links **x (Brand sticker)** or **d (Tasting sample)** to any condition.  

**Cited Trajectory:**  
- R08: `first_order=true, member=true, gift_wrap=true, courier=true` → Box included `a, b, f, y` (task failed, suggesting `e` was missing and `y` was unneeded).
