---
name: multi-select-gb02-r18
description: |
  Gift Box Packing Rules for Profile-17 with shared tea/cookies packing
---

# Gift Box Packing Rules for Profile-17  
**Applicability Conditions:**  
- **Item `c` (Birthday card):** Required **only if** `gift_wrap` is true.  
- **Item `f` (Extra cushioning pad):** Required **only if** `courier` is true.  
- **Item `e` (Decorative ribbon):** Required **only if** `gift_wrap` is true.  
- **Items `d` (Tasting sample), `x` (Brand sticker), `y` (Coaster):** Not required under the observed conditions.  

**Procedure:**  
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: tea and cookies]  
2. Pack `f` if `courier` is true.  
3. Pack `c` and `e` only if `gift_wrap` is true.  
4. Seal the box only after confirming all required items are included and no extras are present.  

**Unresolved Uncertainty:**  
- The necessity of `d`, `x`, and `y` remains untested. For example, `x` might be required for members (`member` true), but this was not observed in the provided trajectory.  
- The inclusion of `c` in R18 (where `gift_wrap` was false) was incorrect, but this does not establish a universal "never" rule for `c` (e.g., `c` could still be required in other contexts).  

**Citations:**  
- **R18:** The final box included `c` (Birthday card) despite `gift_wrap` being false, leading to a failed task. This suggests `c` is not required when `gift_wrap` is false.  
- **R18:** `f` (Extra cushioning) was included, aligning with `courier` being true.  
- **R18:** `a` and `b` were included unconditionally, consistent with their "always required" status.  

**Note:** This skill applies only to the observed profile (`birthday` true, `gift_wrap` false, `courier` true). Other profiles may require adjustments.
