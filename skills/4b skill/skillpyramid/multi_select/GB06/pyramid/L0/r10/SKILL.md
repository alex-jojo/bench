---
name: multi-select-gb06-r10
description: |
  Gift Packing Skill for Profile-01
---

```markdown
# Gift Packing Skill for Profile-01

## Applicability
- **a (Tea)**: Required when `birthday` is true (confirmed by R10's successful packing in a different context, but not explicitly tied to order attributes here).  
- **b (Cookies)**: Required when `birthday` is true (R10 packed it, but no explicit attribute rule is confirmed).  
- **c (Birthday card)**: **Always required** when `birthday` is true (R10 failed to include it, leading to `task_success`: false).  
- **d (Tasting sample)**: **Never required** (not packed in R10 or any known context).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (R10 packed it, but `gift_wrap` was false; this is an untested possibility).  
- **f (Extra cushioning pad)**: **Never required** (not packed in R10 or any known context).  
- **x (Brand sticker)**: **Never required** (not packed in R10 or any known context).  
- **y (Coaster)**: **Never required** (not packed in R10 or any known context).  

## Packing and Sealing Procedure
1. **Pack items** based on order attributes:  
   - If `birthday` is true, **include c (Birthday card)**.  
   - If `gift_wrap` is true, **include e (Decorative ribbon)**.  
   - Other items (a, b, d, f, x, y) are **not required** unless explicitly tied to other attributes (e.g., `first_order` or `member`, but no evidence supports this).  

2. **Seal** only when the box contains **exactly one unit of every required item** and **no extras**.  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: Packed in R10 despite `gift_wrap` being false. This suggests an untested possibility (e.g., `gift_wrap` might not always determine ribbon inclusion).  
- **a (Tea)** and **b (Cookies)**: No clear attribute rules are confirmed. Their inclusion in R10 may be due to unrelated factors (e.g., default items).  

## Cited Evidence
- **R10**: Failed to include **c (Birthday card)** when `birthday` was true, leading to `task_success`: false. This confirms **c is always required** for `birthday` = true.  
- **R10**: Packed **b (Cookies)** and **e (Decorative ribbon)** despite `gift_wrap` = false, suggesting **e may be required independently** (untested).  
```
