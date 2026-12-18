---
name: multi-select-gb04-r17
description: |
  Skill: Gift Box Packing Policy for Profile-30 with base gift wrap reuse
---

### Skill: Gift Box Packing Policy for Profile-30

#### Applicability Rules
- **Base Items (gift_wrap = true):**  
  [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items a, b, e]  
- **Item `d` (Tasting sample):** Required **only if** `gift_wrap` is true.  
  *Evidence:* Included in R17’s sealed box when `gift_wrap` was true.  
- **Item `f` (Extra cushioning pad):** Required **only if** `gift_wrap` is true.  
  *Evidence:* Included in R17’s sealed box when `gift_wrap` was true.  

#### Packing and Sealing Procedure
1. **Trigger base gift wrap items** via `gift-wrap-base-items` when `gift_wrap` is true.  
2. **Pack `d` (Tasting sample)** if `gift_wrap` is true.  
3. **Pack `f` (Extra cushioning pad)** if `gift_wrap` is true.  
4. **Seal** the box only after confirming all required items are included and no extras are present.  

#### Unresolved Uncertainty
- **Items `c` (Birthday card), `x` (Brand sticker), `y` (Coaster):**  
  - No evidence in R17 confirms their inclusion conditions.  
  - Possible dependencies on other attributes (e.g., `birthday`, `member`, `courier`) remain untested.  

#### Notes
- The policy prioritizes `gift_wrap` as a key trigger for additional items.  
- A single example cannot establish universal rules (e.g., `a` and `b` might depend on other attributes in other profiles).  

**Cited Trajectory:** R17 (Steps 1–5).
