---
name: multi-select-gb02-r02
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

**Applicability Rules (based on R02):**  
- **`e` (Decorative ribbon):** Included when `gift_wrap` is true.  
- **`b` (Cookies):** Included when `first_order` is true.  
- **`a` (Tea):** Included when `first_order` is true.  
- **`f` (Extra cushioning pad):** Included when `courier` is true.  

**Packing Procedure:**  
1. Pack one unit of `e` (Decorative ribbon) if `gift_wrap` is true.  
2. Pack one unit of `b` (Cookies) and `a` (Tea) if `first_order` is true.  
3. Pack one unit of `f` (Extra cushioning pad) if `courier` is true.  
4. Seal the box when all required items are packed.  

**Unresolved Uncertainties:**  
- **`c` (Birthday card):** Not included despite `birthday` being true. No evidence links `birthday` to inclusion of `c` in this case.  
- **`d` (Tasting sample), `x` (Brand sticker), `y` (Coaster):** No conditions identified for their inclusion or exclusion.  

**Observation Constraints:**  
- R02 confirms `e`, `b`, `a`, and `f` are required under the profile `birthday=true, first_order=true, gift_wrap=true, courier=true`.  
- No alternative explanations are ruled out due to limited data.  

**Note:** This rule set is provisional and must be validated against additional trajectories.
