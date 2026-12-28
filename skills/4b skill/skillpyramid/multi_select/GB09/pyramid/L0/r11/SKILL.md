---
name: multi-select-gb09-r11
description: |
  Skill: Gift Box Packing Policy for Profile-30
---

```markdown
### Skill: Gift Box Packing Policy for Profile-30

**Applicability:**
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `first_order` is true.  
- **c (Birthday card):** Not required if `birthday` is false.  
- **d (Tasting sample):** Required if `courier` is true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  
- **x (Brand sticker):** Required if `member` is true.  
- **y (Coaster):** Required if `gift_wrap` is true.  

**Packing and Sealing Procedure:**  
1. Pack items based on the above conditions.  
2. Use `pack(item)` for each required item.  
3. Seal the box only when it contains exactly one unit of every required item and no others.  

**Unresolved Uncertainty:**  
- The inclusion of **d (Tasting sample)** and **f (Extra cushioning pad)** is tied to `courier` being true, but no other episodes confirm this rule.  
- The requirement for **x (Brand sticker)** when `member` is true is based on a single episode, and no evidence rules it out.  

**Evidence:**  
- **R11:** The box included `y`, `b`, `f`, `e`, `d`, `a` but excluded `x` (member: true). The task_success was false, indicating `x` was missing. This supports the rule that `x` is required when `member` is true.  
- **R11:** The presence of `e`, `y`, `f`, `d`, `a`, and `b` aligns with `gift_wrap` and `courier` being true.  
- **R11:** The absence of `c` (birthday: false) confirms it is not required.  
```
