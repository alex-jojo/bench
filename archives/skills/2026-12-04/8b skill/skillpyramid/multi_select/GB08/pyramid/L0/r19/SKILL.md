---
name: multi-select-gb08-r19
description: |
  Gift Packing Skill (Provisional)
---

```markdown
# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required when `member` is true (observed in R19).  
- **b (Cookies)**: Required when `member` is true (observed in R19).  
- **c (Birthday card)**: Not included in R19 (`birthday` was false). May be conditionally required when `birthday` is true.  
- **d (Tasting sample)**: Required when `gift_wrap` is false (observed in R19).  
- **e (Decorative ribbon)**: No evidence in R19; could depend on `gift_wrap` or `courier`.  
- **f (Extra cushioning pad)**: No evidence in R19; may depend on `courier` or `first_order`.  
- **x (Brand sticker)**: No evidence in R19; may depend on `member` or `first_order`.  
- **y (Coaster)**: No evidence in R19; may depend on `courier` or `gift_wrap`.  

## Packing & Sealing Procedure
1. Pack `d` (Tasting sample) if `gift_wrap` is false.  
2. Pack `b` (Cookies) and `a` (Tea) if `member` is true.  
3. Seal only after confirming all required items are included (no extra or missing units).  

## Unresolved Uncertainty
- **Conditional dependencies**: Rules for `e`, `f`, `x`, and `y` remain untested. For example, `e` might be required for `gift_wrap` (true), but no data exists.  
- **Conflicting possibilities**: `c` (Birthday card) could be required for `birthday` (true), but R19’s `birthday` was false and `c` was excluded.  
- **Generalization limits**: This skill applies only to the observed profile (`birthday`: false, `member`: true, `gift_wrap`: false). Other profiles may require adjustments.  

## Cited Evidence
- **R19**: Successful box contained `d`, `b`, `a` under `gift_wrap`: false and `member`: true.  
- **Constraints**: No failed attempts in R19 to rule out alternative rules.  
```
