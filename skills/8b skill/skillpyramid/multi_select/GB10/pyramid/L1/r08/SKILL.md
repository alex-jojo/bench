---
name: multi-select-gb10-r08
description: |
  Gift-Packing Skill for Profile-22 with gift_wrap integration
---

## Gift-Packing Skill for Profile-22

### Applicability Rules
- **Item 'b' (Cookies)**: Required when `first_order` is true.  
- **Item 'a' (Tea)**: Required when `member` is true.  
- **Item 'f' (Extra cushioning pad)**: Required when `courier` is true.  
- **Item 'd' (Tasting sample)**: Required when `first_order` is true.  
- **Items 'c' (Birthday card), 'e' (Decorative ribbon), 'x' (Brand sticker), 'y' (Coaster)**: No clear rule established. Unresolved alternatives include potential dependency on `gift_wrap` (false in R08) or other unobserved attributes.

### Packing Procedure
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: core gift-wrap items]  
2. **Pack 'b' (Cookies)** if `first_order` is true.  
3. **Pack 'a' (Tea)** if `member` is true.  
4. **Pack 'f' (Extra cushioning pad)** if `courier` is true.  
5. **Pack 'd' (Tasting sample)** if `first_order` is true.  
6. **Seal** the box after adding all required items (no extra units).  

### Unresolved Uncertainty
- The absence of `gift_wrap` (false in R08) does not rule out the possibility that `gift_wrap` could influence inclusion of 'c', 'e', 'x', or 'y' in other profiles.  
- The inclusion of 'd' (Tasting sample) may depend on `first_order` alone, but this cannot be generalized without additional examples.  
- No evidence confirms or denies the necessity of 'c', 'e', 'x', or 'y' in this profile.
