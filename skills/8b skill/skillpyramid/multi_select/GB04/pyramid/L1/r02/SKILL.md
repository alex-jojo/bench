---
name: multi-select-gb04-r02
description: |
  Gift Box Packing Rules with Base Gift Wrap Requirements
---

### Skill: Gift Box Packing Rules with Base Gift Wrap Requirements

#### Applicability Rules
- **Base Gift Wrap Items**: Required **only when** `gift_wrap` is **true`. This is handled by the `gift-wrap-base-items` skill.  
- **Item `c` (Birthday card)**: Required **only when** `birthday` is **true`.  
- **Item `x` (Brand sticker)**: Required **only when** `gift_wrap` is **true` (but this is already covered by the base skill).  
- **Item `a` (Tea)**: Required **when** `member` is **true` (in addition to base requirements).  
- **Item `b` (Cookies)**: Required **when** `first_order` is **true` (in addition to base requirements).  
- **Item `f` (Extra cushioning pad)**: Required **only when** `courier` is **true`.  
- **Item `y` (Coaster)**: Required **only when** `gift_wrap` is **true` (but this is already covered by the base skill).  

#### Packing & Sealing Procedure
1. **Base Requirements (gift_wrap = true)**:  
   [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: a, b, e]  
2. **Additional Items**:  
   - Pack `a` (Tea) if `member` is true.  
   - Pack `b` (Cookies) if `first_order` is true.  
   - Pack `c` (Birthday card) **only if** `birthday` is true.  
   - Pack `f` (Extra cushioning pad) **only if** `courier` is true.  
3. **Seal** only when the box contains **exactly** the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Item `b`** (Cookies): Included in a case where `first_order` is false, but no evidence confirms or rules out its inclusion.  
- **Item `y`** (Coaster): Included in a case where `gift_wrap` is false, but no evidence confirms or rules out its inclusion.  
- **Item `f`** (Extra cushioning pad): Included in a case where `courier` is false, but no evidence confirms or rules out its inclusion.  

#### Evidence Cited
- **Trajectory R02**: Task failed due to incorrect inclusion of `c` (Birthday card) when `birthday` is false, and inclusion of `x`, `f`, `y` when their conditions (e.g., `gift_wrap`, `courier`) are false.  
- **Reward Analysis**: Items `a` and `b` earned rewards, while `x`, `y`, `f`, and `c` did not, suggesting they may be unneeded or extra.
