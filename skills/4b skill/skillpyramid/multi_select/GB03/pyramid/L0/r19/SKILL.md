---
name: multi-select-gb03-r19
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **a (Tea)**: Not required.  
- **b (Cookies)**: Not required.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Not required.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Not required.  
- **x (Brand sticker)**: Not required.  
- **y (Coaster)**: Required if `gift_wrap` is true.  

## Packing and Sealing Procedure
1. **Pack `c`** if `birthday` is true.  
2. **Pack `e`** if `gift_wrap` is true.  
3. **Pack `y`** if `gift_wrap` is true.  
4. **Seal** only after confirming the box contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **`d` (Tasting sample)**: Not required in this profile, but its inclusion in R19 (step 2) may be due to untested possibilities (e.g., `first_order` or `member` attributes).  
- **`x` (Brand sticker)**: Not required, but its absence in R19 (step 5) could be due to unresolved conditions (e.g., `courier` or `member`).  

## Cited Evidence
- **R19**:  
  - `birthday`: true → `c` is packed.  
  - `gift_wrap`: true → `e` is missing (untested possibility), `y` is packed.  
  - `courier`: true → `y` is packed.  
  - Extra items (`a`, `b`, `f`) are untested and not required.  
```
