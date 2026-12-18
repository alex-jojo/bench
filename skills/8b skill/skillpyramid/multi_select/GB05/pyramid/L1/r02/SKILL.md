---
name: multi-select-gb05-r02
description: |
  Gift Box Packing Policy for Profile-23 with conditional item reuse
---

### Skill: Gift Box Packing Policy for Profile-23

#### Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true.  
- **e (Decorative ribbon)**: Required **if** `courier` is true.  
- **b (Cookies)**: Required **if** `first_order` is true.  
- **d (Tasting sample)**: Required **if** `member` is true.  
- **a (Tea)**: Required **if** `courier` or `first_order` is true.  

#### Packing & Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: order attributes are evaluated | provides: conditional item inclusion]
2. Pack items based on the evaluated attributes using the shared conditional logic.
3. Seal the box only when it contains exactly one unit of each required item and no others.  

#### Unresolved Uncertainty
- **Item `a` (Tea)**: Its inclusion depends on `courier` or `first_order`, but this rule could be an untested possibility.  
- **Items `f` (Extra cushioning pad)** and **`y` (Coaster)**: Not included, but their inclusion conditions are not determined.  
- **Item `e` (Decorative ribbon)**: Could be required unconditionally, but this is untested.  

#### Notes
- The policy uses at most two attributes per item.  
- `gift_wrap` is false in this case, yet `e` is included, suggesting it is not tied to `gift_wrap`.  

### Cited Trajectory
- Steps 1–6 confirm inclusion of `e`, `c`, `b`, `d`, and `a` under the given attributes.
