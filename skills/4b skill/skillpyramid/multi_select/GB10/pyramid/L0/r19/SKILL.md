---
name: multi-select-gb10-r19
description: |
  Skill: Gift Packing for Birthday and Courier Orders
---

```markdown
### Skill: Gift Packing for Birthday and Courier Orders

**Applicability:**
- **a (Tea):** Never required.  
- **b (Cookies):** Never required.  
- **c (Birthday card):** Required when `birthday` is true.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Required when `courier` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Required when `courier` is true.  

**Packing and Sealing Procedure:**  
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `e`, `f`, and `y` if `courier` is true.  
3. **Seal** only after confirming the box contains exactly one unit of each required item (no extras, no missing items).  

**Unresolved Uncertainty:**  
- The inclusion of `f` (Extra cushioning pad) may depend on both `courier` and `gift_wrap`, but `gift_wrap` is false in this profile.  
- The requirement for `e` (Decorative ribbon) is untested in cases where `courier` is true but `birthday` is false.  

**Evidence:**  
- **R19:** Failed to include `c` (Birthday card) and `e` (Decorative ribbon) when `birthday` and `courier` were true, leading to `task_success: false`.  
- **R19:** Included `f` and `y` (both required for `courier`), but missed `c` and `e`, indicating these are critical for correct sealing.  
```
