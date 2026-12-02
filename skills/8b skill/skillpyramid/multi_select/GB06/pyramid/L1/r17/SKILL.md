---
name: multi-select-gb06-r17
description: |
  Skill: Gift Box Packing Rules with reuse for decorative ribbon
---

### Skill: Gift Box Packing Rules

**Applicability Rules:**
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In R17, `birthday` was true, but `c` was absent from the final box, leading to task failure. This suggests `c` is required for birthdays.  
- **Item `e` (Decorative ribbon):** [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: e inclusion]  
- **Item `y` (Coaster):** Required **if** `first_order` is true.  
  *Evidence:* In R17, `first_order` was true, and `y` was included (rewarded).  

**Unresolved Uncertainty:**  
- **Item `d` (Tasting sample):** Included in R17 but not explicitly tied to any attribute. Could be optional or required under untested conditions (e.g., `gift_wrap` or `courier`).  
- **Item `a` (Tea) and `b` (Cookies):** Included in R17 but not linked to any attribute. May be optional or required under untested rules (e.g., `member` or `courier`).  

**Procedure:**  
1. Pack `y` if `first_order` is true.  
2. [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: e inclusion]  
3. Pack `c` if `birthday` is true.  
4. Seal only when the box contains exactly the required items (no extras).  

**Untested Possibilities:**  
- Could `d` or `a/b` be required for `gift_wrap` or `member`?  
- Might `x` (Brand sticker) be required for `first_order` or `member`?  

**Evidence Rules Out:**  
- `c` is not required for `gift_wrap` or `courier`.  
- `d`, `a`, and `b` are not required for `birthday` or `first_order`.  

**Citation:** Trajectory R17 (steps 1–6).
