---
name: multi-select-gb10-r17
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **a (Tea)**: Always required (observed in successful box, but untested in other profiles).  
- **b (Cookies)**: Always required (observed in successful box, but untested in other profiles).  
- **c (Birthday card)**: Required when `birthday` is true (confirmed in this case).  
- **d (Tasting sample)**: Always required (observed in successful box, but untested in other profiles).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in this case).  
- **f (Extra cushioning pad)**: Required when `courier` is true (confirmed in this case).  
- **x (Brand sticker)**: Unresolved; not included in this case but may depend on `member` or `first_order`.  
- **y (Coaster)**: Unresolved; not included in this case but may depend on `member` or `first_order`.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d` **always** (based on this profile's success).  
2. **Pack** `c` if `birthday` is true.  
3. **Pack** `e` if `gift_wrap` is true.  
4. **Pack** `f` if `courier` is true.  
5. **Seal** when the box contains exactly one unit of each required item (no extras, no missing items).  

## Unresolved Uncertainty
- **x** and **y** may depend on `member` or `first_order` (not tested in this profile).  
- **a**, **b**, **d** could be conditionally required (e.g., via `gift_wrap`), but their inclusion here is unverified.  
- **f** may also depend on `member` (not tested in this profile).  

## Cited Evidence
- **R17**: Successful box includes `d`, `e`, `f`, `a`, `b`, `c` with `birthday`, `gift_wrap`, and `courier` true.  
- **R17**: `x` and `y` are absent, but no evidence rules them out.  
```
