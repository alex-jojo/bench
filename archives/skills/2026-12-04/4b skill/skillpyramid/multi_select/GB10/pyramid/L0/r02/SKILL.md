---
name: multi-select-gb10-r02
description: |
  Skill: Pack and Seal Based on Order Attributes
---

```markdown
### Skill: Pack and Seal Based on Order Attributes

**Applicability:**
- **a (Tea):** Required when `member` is true and `gift_wrap` is false.  
- **b (Cookies):** Required when `first_order` is false and `birthday` is false.  
- **d (Tasting sample):** Required when `courier` is false and `gift_wrap` is false.  
- **c (Birthday card):** Never required (birthday is false).  
- **e (Decorative ribbon):** Never required (gift_wrap is false).  
- **f (Extra cushioning pad):** Unresolved (no evidence in this trajectory).  
- **x (Brand sticker):** Unresolved (no evidence in this trajectory).  
- **y (Coaster):** Never required (unneeded in this case, as shown by failed sealing).  

**Packing Procedure:**  
1. Pack `a`, `b`, and `d` based on the attributes.  
2. Seal the box only after confirming it contains exactly one unit of each required item.  

**Sealing Procedure:**  
- Seal the box **only** when it contains exactly one unit of each required item (a, b, d) and no others.  

**Unresolved Uncertainty:**  
- **f (Extra cushioning pad)** and **x (Brand sticker)** may be required under different attribute combinations not tested in this trajectory.  
- **y (Coaster)** is unneeded in this case, but its inclusion could depend on untested conditions (e.g., `gift_wrap` being true).  

**Evidence:**  
- Trajectory R02 (step 5): Sealing failed due to inclusion of `y` (Coaster), which is unneeded.  
- Trajectory R02 (steps 1–4): `a`, `b`, `d` were packed successfully, confirming their requirement.  
- Trajectory R02 (step 2): `y` was packed but not rewarded, indicating it is unneeded.  
```
