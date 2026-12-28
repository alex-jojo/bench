---
name: multi-select-gb05-r17
description: |
  Gift Packing Skill for Profile-02
---

```markdown
# Gift Packing Skill for Profile-02

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **c (Birthday card)**: Not required (birthday is false).  
- **d (Tasting sample)**: Not required (gift_wrap is false).  
- **e (Decorative ribbon)**: Not required (gift_wrap is false).  
- **f (Extra cushioning pad)**: Not required.  
- **x (Brand sticker)**: Not required (member is true, but not confirmed by this example).  
- **y (Coaster)**: Not required.  

## Packing and Sealing Procedure
1. **Pack `a`** (Tea) if `member` is true.  
2. **Pack `b`** (Cookies) if `member` is true.  
3. **Seal** the box only after confirming exactly one unit of each required item (a and b).  

## Unresolved Uncertainty
- **`x` (Brand sticker)**: While `member` is true, the example includes it without reward, suggesting it may not be required. However, alternative explanations exist (e.g., it could be required in other profiles).  
- **`e` (Decorative ribbon)**: The example includes it without reward, but `gift_wrap` is false, which may or may not influence its inclusion.  
- **`c` (Birthday card)**: The example includes it despite `birthday` being false, but this may be an error or a case where `birthday` is not the sole determinant.  

## Evidence
- **R17**: The sealed box contains `a`, `b`, `c`, `d`, `e`, `x` but fails due to incorrect items. `a` and `b` were rewarded (first successful packs), confirming their requirement. Other items were packed but not rewarded, indicating they may be unneeded.  
```
