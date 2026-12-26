---
name: multi-select-gb11-r14
description: |
  Gift Packing Skill for Profile-30 with conditional item inclusion
---

## Gift Packing Skill for Profile-30 with Conditional Item Inclusion

### Applicability Rules
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `courier` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Untested; possible conditions unknown.  
- **x (Brand sticker)**: Untested; possible conditions unknown.  
- **y (Coaster)**: Untested; possible conditions unknown.  

### Packing and Sealing Procedure
1. **Check order attributes**: Confirm `first_order`, `member`, `courier`, `gift_wrap`, and `birthday`.  
2. **[reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion]**  
3. **Seal the box** only after all required items are packed (no extra items).  

### Unresolved Uncertainty
- **Items f, x, y**: No evidence in this trajectory to determine their inclusion conditions.  
- **Overlaps**: Could items be required by combinations of attributes (e.g., `member` and `gift_wrap`)? Not tested here.  
- **Exclusions**: The absence of `c` (Birthday card) when `birthday` is false does not rule out its inclusion in other profiles.  

### Cited Evidence
- **Trajectory R14**: `gift_wrap` (true) → `e` included; `courier` (true) → `d` included; `member` (true) → `b` included; `first_order` (true) → `a` included.  
- **No contradictions**: All packed items align with their respective attribute conditions.
