---
name: multi-select-gb03-r07
description: |
  When to use multi-select-gb03-r07.
---

# Gift Packing Skill for Profile-02

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **d (Tasting sample)**: Required when `first_order` is false.  
- **c (Birthday card)**: Pack when `birthday` is true.  
- **e (Decorative ribbon)**: Unresolved; may depend on `gift_wrap` or `courier`.  
- **f (Extra cushioning pad)**: Unresolved; may depend on `courier`.  
- **x (Brand sticker)**: Unresolved; may depend on `member` or `first_order`.  
- **y (Coaster)**: Unresolved; may depend on `gift_wrap`.  

## Packing and Sealing Procedure
1. **Pack** `a` (Tea) if `member` is true.  
2. **Pack** `b` (Cookies) if `member` is true.  
3. **Pack** `d` (Tasting sample) if `first_order` is false.  
4. [reuse skill: pack-birthday-card-on-birthday when: birthday is true provides: pack c]  
5. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **e, f, x, y**: No evidence from this trajectory to determine their inclusion conditions. These items may depend on unobserved attributes or store-specific policies not captured in this example.  

## Cited Evidence
- **R07**: The box contained `a`, `b`, `d` (correct) but included `c` (incorrect) when `birthday` was false. This confirms `c` is never required when `birthday` is false.  
- **R07**: `a` and `b` were packed when `member` was true, and `d` was packed when `first_order` was false.
