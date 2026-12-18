---
name: multi-select-gb05-r15
description: |
  Gift Box Packing Policy with conditional item inclusion
---

### Skill: Gift Box Packing Policy with Conditional Item Inclusion

#### Applicability Rules
[reuse skill: conditional-item-packing-based-on-order-attributes | when: order attributes are evaluated | provides: conditional item inclusion logic]

- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **d (Tasting sample)**: Required if `courier` is true.  
- **y (Coaster)**: Required if `courier` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true.  
- **x (Brand sticker)**: **Unresolved**. Evidence from R15 rules out inclusion when `gift_wrap` is false and `member` is true, but no definitive condition is established.  

#### Packing and Sealing Procedure
1. Use the conditional-item-packing-based-on-order-attributes skill to evaluate attribute-based item inclusion.  
2. Pack **a**, **b**, **d**, and **y** if their respective conditions (`first_order`, `courier`) are met.  
3. Pack **c**, **e**, **f** if `birthday`, `gift_wrap` is true.  
4. Avoid packing **x** unless further evidence confirms its inclusion criteria.  
5. Seal only when the box contains exactly the required items and no others.  

#### Unresolved Uncertainty
- **x (Brand sticker)**: The episode (R15) shows that including **x** when `gift_wrap` is false and `member` is true results in an incorrect box. This rules out a direct dependency on `member` or `gift_wrap` for **x**. However, no other conditions are tested, leaving its inclusion criteria unconfirmed.  

#### Cited Evidence
- **R15**: The final box included **x** (reward 0) and excluded **y**, leading to a failed task. This confirms **x** is not required under the given profile.
