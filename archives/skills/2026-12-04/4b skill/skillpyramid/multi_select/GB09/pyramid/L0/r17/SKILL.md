---
name: multi-select-gb09-r17
description: |
  Skill: Gift Box Packing for Courier Delivery with Gift Wrap
---

```markdown
### Skill: Gift Box Packing for Courier Delivery with Gift Wrap

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true and `courier` is true.  
- **b (Cookies):** Required when `gift_wrap` is true and `courier` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **c (Birthday card):** Required only if `birthday` is true.  
- **e (Decorative ribbon):** Untested; may be required under unconfirmed conditions (e.g., `gift_wrap` true and `birthday` true).  
- **x (Brand sticker):** Untested; not included in this trajectory.  
- **y (Coaster):** Untested; not included in this trajectory.  

**Packing and Sealing Procedure:**  
1. **Pack items** based on the above conditions.  
2. **Seal** the box only when it contains exactly one unit of each required item (no extras, no missing items).  

**Unresolved Uncertainty:**  
- The inclusion of `e` (ribbon) or `x` (sticker) depends on unverified attributes (e.g., `birthday` or `member`).  
- The necessity of `y` (coaster) is not determined by this trajectory.  

**Evidence:**  
- Trajectory R17 (successful): `gift_wrap` true, `courier` true → packed `a`, `b`, `f`.  
- `birthday` false → `c` not included.  
- `courier` true → `f` required.  
- `gift_wrap` true → `a`, `b` included (but not `e` or `c`).  

**Note:** This skill is provisional and may require refinement with additional trajectories.  
```
