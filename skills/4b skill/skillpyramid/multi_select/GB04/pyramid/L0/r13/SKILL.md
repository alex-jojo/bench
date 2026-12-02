---
name: multi-select-gb04-r13
description: |
  Skill: Gift Packing for Profile-17
---

```markdown
### Skill: Gift Packing for Profile-17

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is false.  
- **b (Cookies):** Required when `gift_wrap` is false.  
- **c (Birthday card):** Required when `birthday` is true.  
- **d (Tasting sample):** Not required (untested).  
- **e (Decorative ribbon):** Not required (untested).  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **x (Brand sticker):** Required when `courier` is true.  
- **y (Coaster):** Not required (untested).  

**Packing Procedure:**  
1. Pack `f` and `x` if `courier` is true.  
2. Pack `a` and `b` if `gift_wrap` is false.  
3. Pack `c` if `birthday` is true.  

**Sealing Procedure:**  
- Seal only after confirming the box contains exactly one unit of each required item and no extras.  

**Unresolved Uncertainties:**  
- **d, e, y:** No evidence rules out their inclusion in this profile.  
- **c:** Missing in this episode despite `birthday` being true, suggesting a possible error in the episode’s outcome.  
- **a, b:** Included in this episode when `gift_wrap` is false, but no rule explicitly links them to attributes.  

**Evidence Cited:**  
- **R13 (Step 3-7):** `a`, `b`, `f`, `x` included; `c` excluded.  
- **R13 (Outcome):** `task_success` false due to missing `c` (required by `birthday` = true).  
```
