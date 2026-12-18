---
name: multi-select-gb03-r07
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion

#### Applicability Rules
- **a (Tea)**: Required if `member` is true.  
- **b (Cookies)**: Required if `first_order` is false.  
- **c (Birthday card)**: Required **only if** `birthday` is true.  
- **d (Tasting sample)**: Required if `gift_wrap` is false.  
- **x (Brand sticker)**: Required if `gift_wrap` is true.  
- **y (Coaster)**: Required if `gift_wrap` is true.  

#### Packing and Sealing Procedure
1. Pack items based on the above conditions.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap is true or courier is true | provides: e and f inclusion based on attributes]  
3. Seal the box **only** when the box contains **exactly** the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Item c (Birthday card)**: While `birthday` is false in this case, the evidence rules out its inclusion here. However, it could still be required in other scenarios where `birthday` is true.  

#### Cited Evidence
- **Trajectory R07**: Packing `c` (Birthday card) when `birthday` is false led to a failed task (`task_success`: false). This confirms that `c` is **not required** when `birthday` is false.  
- **Trajectory R07**: Items `a`, `b`, and `d` were rewarded (1 point each), aligning with their conditions (`member`: true, `first_order`: false, `gift_wrap`: false).  

#### Note
This skill applies to orders with `gift_wrap` false and `birthday` false. Other profiles may require adjustments based on additional data.
