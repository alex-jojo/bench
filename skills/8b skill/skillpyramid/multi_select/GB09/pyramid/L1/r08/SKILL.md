---
name: multi-select-gb09-r08
description: |
  Skill: Gift Box Packing Rules with Courier Cushioning
---

### Skill: Gift Box Packing Rules with Courier Cushioning  
**Applicability:**  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **c (Birthday card):** Required if `birthday` is true.  
- **a (Tea), b (Cookies), d (Tasting sample):** Possibly required if `first_order` is true, but this is untested.  
- **x (Brand sticker), y (Coaster):** No clear rule derived from this example; may depend on other attributes or contextual factors.  
- **f (Extra cushioning pad):** Required if `courier` is true (via reuse).  

**Procedure:**  
1. If `gift_wrap` is true, pack `e` (Decorative ribbon).  
2. If `birthday` is true, pack `c` (Birthday card).  
3. For `first_order` true, pack `a`, `b`, and `d` (Tea, Cookies, Tasting sample) as observed in R08.  
4. [reuse skill: pack-f-if-courier | when: `courier` is true | provides: `f` cushioning pad]  
5. Seal the box only after confirming all required items are included and no extras are present.  

**Unresolved Uncertainty:**  
- The inclusion of `a`, `b`, and `d` under `first_order` is untested; other examples may contradict this.  
- `x`, `y` have no established rules in this trajectory.  
- The role of `member` attribute remains undetermined.  

**Citations:**  
- **R08:** `gift_wrap` is true, and `e` is included in the sealed box.  
- **R08:** `birthday` is false, and `c` is excluded, supporting a rule that `c` is required only when `birthday` is true.  
- **R08:** `first_order` is true, and `a`, `b`, `d` are included, suggesting a possible link to `first_order`.  

**Note:** This skill is provisional and must be validated against additional examples.
