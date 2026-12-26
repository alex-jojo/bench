---
name: multi-select-gb09-r04
description: |
  Skill: Birthday Occasion Requires Specific Items
---

```markdown
### Skill: Birthday Occasion Requires Specific Items

**Applicability:**
- **a (Tea):** Required when `birthday` is true.  
- **b (Cookies):** Required when `birthday` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **d (Tasting sample):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `birthday` is true.  
- **x (Brand sticker):** Required when `birthday` is true.  
- **y (Coaster):** Never required.  

**Packing and Sealing Procedure:**  
1. Pack items `a`, `b`, `c`, `d`, `e`, and `x` in any order.  
2. Seal the box only after all six items are packed once.  

**Unresolved Uncertainty:**  
- **y (Coaster):** No evidence rules out its inclusion in cases where `gift_wrap` is true.  
- **f (Extra cushioning pad):** Not observed in any sealed box, but no trajectory explicitly rules it out.  

**Evidence:**  
- Trajectory `R04` (birthday: true) includes `a`, `b`, `c`, `d`, `e`, `x` in the sealed box, confirming their inclusion.  
- No trajectory with `birthday: false` is provided, so conditions for non-birthday cases are not tested.  
- `y` and `f` are never included in any observed sealed box, but this does not rule them out universally.  
```
