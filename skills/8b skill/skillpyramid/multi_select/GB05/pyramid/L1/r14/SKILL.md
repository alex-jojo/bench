---
name: multi-select-gb05-r14
description: |
  Skill: Gift Box Packing Policy for First-Time Members with Conditional Item Packing
---

### Skill: Gift Box Packing Policy for First-Time Members with Conditional Item Packing

#### Applicability Rules
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `first_order` is true.  
- **c (Birthday card):** Never required (no evidence of inclusion in successful boxes).  
- **d (Tasting sample):** Required if `gift_wrap` is true; otherwise, untested.  
- **e (Decorative ribbon):** Never required (no evidence of inclusion in successful boxes).  
- **f (Extra cushioning pad):** Never required (no evidence of inclusion in successful boxes).  
- **x (Brand sticker):** Required if `member` is true; however, **evidence rules out its inclusion in this case** (R14: `member` is true, but packing `x` earned 0 reward, indicating it was unneeded).  
- **y (Coaster):** Required if `courier` is true; otherwise, untested.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: `first_order` or `member` or `gift_wrap` or `courier` | provides: conditional item inclusion based on order attributes]
2. **Seal** only when the box contains exactly the required items (no extras or omissions).  

#### Unresolved Uncertainty
- **`x` (Brand sticker):** The policy may require it for `member` = true, but **R14 contradicts this** (packed `x` without reward). Further data is needed to resolve this conflict.  
- **`d` (Tasting sample):** No evidence confirms or denies its inclusion when `gift_wrap` = false.  
- **`y` (Coaster):** No data exists to determine its inclusion conditions.  

#### Cited Evidence
- **R14:** `first_order` = true, `member` = true, `gift_wrap` = false. Packed `d`, `x`, `a`, `b` but failed due to unneeded items (`d`, `x`).
