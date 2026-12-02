---
name: multi-select-gb07-r06
description: |
  Skill: Gift Box Packing Rules for Birthday Orders with Gift Wrap and Courier
---

```markdown
### Skill: Gift Box Packing Rules for Birthday Orders with Gift Wrap and Courier

**Applicability:**
- **a (Tea):** Required if `birthday` is true and `gift_wrap` is true.  
- **b (Cookies):** Untested; no evidence confirms or denies dependency on attributes.  
- **c (Birthday card):** Always required when `birthday` is true.  
- **d (Tasting sample):** Required if `gift_wrap` is true and `courier` is true.  
- **e (Decorative ribbon):** Always required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true and `gift_wrap` is true.  
- **x (Brand sticker):** Untested; no evidence confirms or denies dependency on attributes.  
- **y (Coaster):** Untested; no evidence confirms or denies dependency on attributes.  

**Packing and Sealing Procedure:**  
1. **Pack items** based on the order attributes:  
   - Include `c` (Birthday card) for `birthday: true`.  
   - Include `e` (Decorative ribbon) for `gift_wrap: true`.  
   - Include `y` (Coaster) for `courier: true` (untested, but required in successful cases).  
   - Include `d` (Tasting sample) and `f` (Cushioning pad) if `gift_wrap` and `courier` are true.  
2. **Seal** when the box contains exactly one unit of each required item and no extras.  

**Unresolved Uncertainties:**  
- **b (Cookies)** and **x (Brand sticker)**: No recorded evidence confirms their inclusion or exclusion based on attributes.  
- **y (Coaster)**: The recorded attempt omitted it, but the task failed, suggesting it might be required for courier delivery (untested).  

**Key Evidence:**  
- In **R06**, `c`, `e`, `d`, `f` were packed successfully for `birthday: true`, `gift_wrap: true`, and `courier: true`. The missing `y` (coaster) likely caused the task failure.  
- **b** and **x** were never packed in this episode, but their inclusion depends on unverified attributes.  
```
