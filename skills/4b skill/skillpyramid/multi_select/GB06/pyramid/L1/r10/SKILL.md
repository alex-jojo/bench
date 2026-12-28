---
name: multi-select-gb06-r10
description: |
  When to use multi-select-gb06-r10.
---

# Gift Packing Skill for Profile-01

## Applicability
- **a (Tea)**: Always required.  
- **b (Cookies)**: Always required.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Always required.  
- **d (Tasting sample)**: Not required.  
- **f (Extra cushioning pad)**: Not required.  
- **x (Brand sticker)**: Not required.  
- **y (Coaster)**: Not required.  

## Packing and Sealing Procedure
1. [reuse skill: attribute-driven-packing | when: first_order is true or birthday is true | provides: attribute-based item packing]
2. [reuse skill: attribute-driven-packing | when: courier is true or gift_wrap is true | provides: attribute-based item packing]
3. Seal the box only after confirming it contains exactly one unit of each required item (a, b, e, and c if applicable) and no others.  

## Unresolved Uncertainty
- **Item d (Tasting sample)**: No evidence in this trajectory confirms its inclusion or exclusion.  
- **Items f, x, y**: No observed correlation with order attributes in this case.  

## Evidence Cited
- **Trajectory R10**: Failed task due to missing `c` (Birthday card) when `birthday` was true. Correct box should include `a`, `b`, `e`, and `c`.  
- **Rewards**: First packs of `a`, `b`, and `e` earned points, confirming their required status.  
- **Sealing**: Sealed box contained only `a`, `b`, and `e`, missing `c` and violating the requirement for `birthday`-true orders.
