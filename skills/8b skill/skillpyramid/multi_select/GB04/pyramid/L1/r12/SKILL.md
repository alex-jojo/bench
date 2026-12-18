---
name: multi-select-gb04-r12
description: |
  Skill: Gift Box Packing Policy with gift-wrap base requirements
---

### Skill: Gift Box Packing Policy with gift-wrap base requirements

**Applicability Rules:**
- **Item c (Birthday card):** Required **only if** `birthday` is true.  
  - *Evidence:* In R12, `birthday` is false, yet the box included `c` (reward 0). This suggests `c` is **not required** here, aligning with the rule.  
  - *Unresolved:* If `birthday` were true, `c` would be required. No conflicting evidence here.  

- **Item y (Coaster):** Required **only if** `gift_wrap` is true.  
  - *Evidence:* In R12, `gift_wrap` is false, yet `y` was packed (reward 0). This confirms `y` is **not required** here.  
  - *Unresolved:* If `gift_wrap` were true, `y` would be required.  

- **Items d (Tasting sample), f (Extra cushioning pad), x (Brand sticker):** Not required in this profile.  
  - *Evidence:* `d` was packed (reward 0), `f` and `x` were not packed. This implies they are **not required** here.  

**Procedure:**  
1. **Base Requirement (gift_wrap = true):**  
   [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: core gift wrap items a, b, e]  
   - This handles the mandatory items for gift wrapping.  

2. **Conditional Additions:**  
   - Pack **c** only if `birthday` is true.  
   - Pack **y** only if `gift_wrap` is true (already covered by base skill).  

3. **Avoid packing:**  
   - **d**, **f**, **x** in this profile.  

4. **Sealing:**  
   - Seal the box only after confirming all required items are included (no extras, no omissions).  

**Unresolved Uncertainty:**  
- Whether **a** and **b** are always required (no evidence confirms or denies this).  
- Why **d** was packed in R12 (could be an untested possibility or a mistake).  

**Cited Evidence:**  
- R12: `birthday`=false, `gift_wrap`=false, `c`, `e`, `y` included (incorrect), `d` included (reward 0).
