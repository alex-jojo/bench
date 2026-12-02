---
name: multi-select-gb06-r18
description: |
  Gift Box Packing Rules with Reuse for Decorative Ribbon
---

### Skill: Gift Box Packing Rules with Reuse for Decorative Ribbon

**Applicability Rules:**
- **a (Tea):** Always required.  
- **b (Cookies):** Always required.  
- **c (Birthday card):** Required **if** `birthday` is true.  
- **x (Brand sticker):** Required **if** `gift_wrap` is true.  
- **y (Coaster):** Required **if** `courier` is true.  

**Unresolved Uncertainty:**  
- **d (Tasting sample):** No clear rule in this trajectory. May be optional or conditionally required (e.g., based on `first_order` or `member`).  
- **f (Extra cushioning pad):** Not included in this trajectory; may depend on untested conditions (e.g., `first_order` or `courier`).  

**Procedure:**  
1. Pack **a** and **b** unconditionally.  
2. If `gift_wrap` is true:  
   a. [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: pack e]  
   b. Pack **x**  
3. If `birthday` is true, pack **c**.  
4. If `courier` is true, pack **y**.  
5. Avoid packing **d**, **f**, or other items unless explicitly required by attributes.  

**Evidence:**  
- In **R18**, the final box included **a**, **b**, **c**, **d**, **e**, **x** (but `birthday` was false, `gift_wrap` was false, and `courier` was true). The task failed, indicating **c**, **d**, and **x** were unneeded.  
- **a** and **b** were rewarded (required), while **x** and **e** were packed but not rewarded (possibly unneeded).  
- **y** was not packed, but `courier` was true, leaving uncertainty about its requirement.  

**Untested Possibilities:**  
- Whether **d** or **f** are required under `first_order` or `member` conditions.  
- Whether **y** is required when `courier` is true.  

**Rule Exclusions:**  
- **c** is not required when `birthday` is false.  
- **e** and **x** are not required when `gift_wrap` is false.
