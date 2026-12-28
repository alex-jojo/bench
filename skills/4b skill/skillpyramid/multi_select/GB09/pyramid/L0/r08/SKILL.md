---
name: multi-select-gb09-r08
description: |
  Skill: Gift Box Packing Policy for Profile-14
---

```markdown
### Skill: Gift Box Packing Policy for Profile-14

**Applicability:**
- **a (Tea):** Required when `first_order` is true.  
- **b (Cookies):** Required when `gift_wrap` is true.  
- **c (Birthday card):** Never required (birthday is false).  
- **d (Tasting sample):** Required when `first_order` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Never required.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Never required.  

**Packing and Sealing Procedure:**  
1. **Pack items** based on the order attributes:  
   - If `gift_wrap` is true, include **b (Cookies)** and **e (Decorative ribbon)**.  
   - If `first_order` is true, include **a (Tea)** and **d (Tasting sample)**.  
2. **Seal** the box only after all required items are packed (no extra items).  

**Unresolved Uncertainty:**  
- The inclusion of **b (Cookies)** when `gift_wrap` is true is based on this single trajectory. No evidence rules out alternative conditions (e.g., `member` or `courier` affecting it).  
- The requirement for **d (Tasting sample)** during `first_order` is untested and could depend on other factors not captured in this profile.  

**Cited Evidence:**  
- Trajectory `R08` (profile-14): Sealed box contains **a, b, d, e** when `gift_wrap` is true and `first_order` is true.  
- `birthday` is false, so **c** is excluded.  
```
