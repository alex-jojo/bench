---
name: multi-select-gb07-r14
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **Item a (Tea)**: Required if `gift_wrap` is true.  
- **Item b (Cookies)**: Required if `gift_wrap` is true.  
- **Item e (Decorative ribbon)**: Always required when `gift_wrap` is true.  
- **Item y (Coaster)**: Always required when `gift_wrap` is true.  
- **Item c (Birthday card)**: Untested; no evidence in R14 (birthday was false, but the box lacked this item).  
- **Item d (Tasting sample)**: Untested; not included in R14.  
- **Item f (Extra cushioning pad)**: Untested; not included in R14.  
- **Item x (Brand sticker)**: Untested; not included in R14.  

#### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: conditional item inclusion]  
   - [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack tea]  
   - [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack cookies]  
   - [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack ribbon]  
   - [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack coaster]  
2. Seal the box only after confirming all required items are included (e.g., `gift_wrap` is true).  
3. Avoid packing **c**, **d**, **f**, or **x** unless additional attributes (e.g., `birthday`, `first_order`) explicitly trigger their inclusion.  

#### Unresolved Uncertainty
- **Item c (Birthday card)**: The absence in R14 (birthday was false) does not rule out its inclusion in other scenarios (e.g., if `birthday` is true).  
- **Items d, f, x**: No evidence supports or contradicts their inclusion rules.  
- **Task Success in R14**: The sealed box (a, b, e, y) was marked as unsuccessful, suggesting missing or incorrect items (e.g., **c** or other attributes not tested here).  

#### Cited Evidence
- **R14**: `gift_wrap` = true, packed **a**, **b**, **e**, **y**; task_success = false.  
- **Unresolved**: No other trajectories provided to validate or refute rules for **c**, **d**, **f**, or **x**.
