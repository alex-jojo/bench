---
name: multi-select-gb10-r20
description: |
  Provisional Skill: Gift Packing for First Order with No Gift Wrap
---

```markdown
# Provisional Skill: Gift Packing for First Order with No Gift Wrap

## Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **f (Extra cushioning pad)**: Required if `first_order` is true.  
- **c (Birthday card)**: Untested possibility (included in this profile but `birthday` is false).  
- **x (Brand sticker)**: Untested possibility (included in this profile but `member` is false).  
- **y (Coaster)**: Untested possibility (included in this profile but `gift_wrap` is false).  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, and `f` if `first_order` is true.  
2. **Do not pack** `c`, `d`, `e` based on attributes.  
3. **Seal** only after confirming the box contains exactly one unit of each required item.  

## Unresolved Uncertainty
- **c (Birthday card)**: Included in this profile despite `birthday` being false. Evidence does not rule out a policy where `birthday` is irrelevant.  
- **x (Brand sticker)**: Included in this profile despite `member` being false. Evidence does not confirm or deny a dependency on membership.  
- **y (Coaster)**: Included in this profile despite `gift_wrap` being false. Evidence does not confirm a dependency on gift wrapping.  

## Cited Evidence
- **Trajectory R20**: Included `a`, `b`, `f`, `c`, `x`, `y` despite `birthday` and `gift_wrap` being false. Task success was false, indicating the sealed box may have violated criteria.  
- **Policy Constraints**: No single example establishes universal rules; alternatives remain possible.  
```
