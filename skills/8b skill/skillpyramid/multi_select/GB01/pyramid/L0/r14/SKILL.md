---
name: multi-select-gb01-r14
description: |
  Gift Box Packing Skill (Provisional)
---

```markdown
# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: In R14, `birthday` was true, and `c` was packed (rewarded).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  *Evidence*: In R14, `gift_wrap` was true, and `e` was packed (rewarded).  
- **a (Tea)**: Unconfirmed applicability.  
  *Uncertainty*: Packed in R14 (rewarded), but task failed. Could be an extra or required under untested conditions (e.g., `first_order` or `member`).  

## Packing & Sealing Procedure
1. Pack `e` if `gift_wrap` is true.  
2. Pack `c` if `birthday` is true.  
3. Avoid packing `a` unless additional attributes (e.g., `first_order`) are confirmed.  
4. Seal only when the box contains exactly the required items (no extras).  

## Unresolved Cases
- **Item `a`**: The evidence does not rule out its inclusion under other attributes (e.g., `first_order`), but its presence in R14 led to a failed task.  
- **Item `y` (Coaster)**: No observations in R14; applicability unknown.  
- **Item `x` (Brand sticker)**: No observations in R14; applicability unknown.  

## Cited Evidence
- **R14**: Task failed despite packing `e`, `a`, and `c`. The presence of `a` may have caused the failure, but this is unconfirmed.  
```
