---
name: multi-select-gb11-r06
description: |
  Gift Packing Skill for Profile-02
---

```markdown
# Gift Packing Skill for Profile-02

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Required when `member` is true.  
- **e (Decorative ribbon)**: Not required (rewarded 0 in R06).  
- **f (Extra cushioning pad)**: Unresolved (not packed in R06).  
- **x (Brand sticker)**: Required when `member` is true (unpacked in R06, leading to task_success: false).  
- **y (Coaster)**: Unresolved (not packed in R06).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `x` if `member` is true.  
2. **Seal** when the box contains exactly one unit of each required item (e.g., `a`, `b`, `d`, `x`).  
3. **Avoid** packing `c`, `e`, `f`, or `y` unless explicitly required by other attributes (e.g., `gift_wrap` or `courier`).  

## Unresolved Uncertainty
- **f (Extra cushioning pad)** and **y (Coaster)**: No evidence rules out their inclusion in this profile.  
- **e (Decorative ribbon)**: May be required in other profiles with `gift_wrap` true, but not in this case.  

## Evidence
- **R06**: Task failed because `x` was missing (required for `member` true).  
- **R06**: `a`, `b`, `d` were packed (rewarded 1), confirming their inclusion.  
- **R06**: `e` was packed but not rewarded (unneeded).  
```
