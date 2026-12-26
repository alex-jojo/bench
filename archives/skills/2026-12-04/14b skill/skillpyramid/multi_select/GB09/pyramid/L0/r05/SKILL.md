---
name: multi-select-gb09-r05
description: |
  Provisional Skill for Gift Packing
---

### Provisional Skill for Gift Packing

**Applicability Rules (based on R05):**
- **`c` (Birthday card):** Required if `birthday` is true.  
  - Observed in R05 (birthday=true), included in box.  
- **`f` (Extra cushioning pad):** Required if `courier` is true.  
  - Observed in R05 (courier=true), included in box.  
- **`b` (Cookies):** Possibly required if `gift_wrap` is true.  
  - Observed in R05 (gift_wrap=true), included in box.  
- **`a` (Tea):** Unclear condition; included in R05 but not explicitly tied to attributes.  
- **`x` (Brand sticker):** Not required if `gift_wrap` is true.  
  - Observed in R05 (gift_wrap=true), packing `x` earned 0 reward.  

**Packing Procedure:**  
1. Pack `c` if `birthday` is true.  
2. Pack `f` if `courier` is true.  
3. Pack `b` if `gift_wrap` is true.  
4. Avoid `x` when `gift_wrap` is true.  

**Unresolved Uncertainties:**  
- **`a` (Tea):** No clear rule derived from R05; may depend on other attributes (e.g., `first_order`).  
- **`e` (Decorative ribbon):** Not tested in R05; could be required for `gift_wrap` but unconfirmed.  
- **`d` (Tasting sample) and `y` (Coaster):** No evidence of inclusion or exclusion in R05.  

**Observation Constraints:**  
- In R05, sealing failed despite including `c`, `b`, `f`, `a`, and `x`. The presence of `x` (reward=0) suggests it was unneeded.  
- No other items (e.g., `e`) were tested in this profile.  

**Note:** This skill is provisional and must be validated against additional trajectories.
