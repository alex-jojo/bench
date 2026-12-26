---
name: multi-select-gb08-r10
description: |
  Gift Packing Skill (Provisional)
---

```markdown
# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Always required.  
- **b (Cookies)**: Always required.  
- **c (Birthday card)**: Required **if** `birthday` is true.  
- **d (Tasting sample)**: **Not required** when `gift_wrap` is false.  
- **f (Extra cushioning pad)**: Required **if** `courier` is true.  
- **e (Decorative ribbon)**, **x (Brand sticker)**, **y (Coaster)**: **Not required** when `gift_wrap` is false.  

## Packing & Sealing Procedure
1. Always pack **a** and **b** first.  
2. If `birthday` is true, pack **c**.  
3. If `courier` is true, pack **f**.  
4. Avoid packing **d**, **e**, **x**, or **y** when `gift_wrap` is false.  
5. Seal only when the box contains exactly **a**, **b**, and any required items (e.g., **c** or **f**).  

## Unresolved Uncertainty
- **d (Tasting sample)**: The single example shows it is not required when `gift_wrap` is false, but no evidence confirms this as a universal rule.  
- **e/x/y**: No data exists to confirm their inclusion conditions beyond `gift_wrap` status.  
- **a/b**: Their universal requirement is supported by this example but not proven in other contexts.  

## Evidence Cited
- **Trajectory R10**:  
  - `birthday` = true, `gift_wrap` = false, `courier` = true.  
  - Failed task due to missing **c** (birthday card) and inclusion of **d** (tasting sample).  
  - Rewards for **a**, **b**, **f** confirmed correctness; **d** was unrewarded.  
```
