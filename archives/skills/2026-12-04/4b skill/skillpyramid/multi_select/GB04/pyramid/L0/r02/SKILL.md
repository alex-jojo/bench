---
name: multi-select-gb04-r02
description: |
  Skill: Gift Packing Rules for Profile-02
---

```markdown
### Skill: Gift Packing Rules for Profile-02

**Applicability:**
- **a (Tea):** Required when `member` is true.  
- **b (Cookies):** Required when `member` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **x (Brand sticker):** Required when `member` is true.  
- **y (Coaster):** Required when `gift_wrap` is false.  
- **f (Extra cushioning pad):** Required when `gift_wrap` is false.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Never required.  

**Packing and Sealing Procedure:**  
1. Pack items based on the above rules.  
2. Use `pack(item)` for each required item.  
3. Seal the box only when it contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- **c (Birthday card):** The recorded attempt included it despite `birthday` being false, suggesting a possible exception or error in the policy. Further evidence is needed to confirm whether `birthday` directly dictates inclusion of `c`.  
- **d (Tasting sample) and e (Decorative ribbon):** No observed inclusion in any recorded attempts, but this does not definitively rule out future cases.  
```
