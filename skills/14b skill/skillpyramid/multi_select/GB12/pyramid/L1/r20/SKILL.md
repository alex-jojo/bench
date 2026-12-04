---
name: multi-select-gb12-r20
description: |
  Skill: Gift Box Packing Policy (Based on R20) with Birthday Card Check
---

# Gift Box Packing Policy (Based on R20) with Birthday Card Check

## Purpose  
Pack gift boxes according to predefined attribute-based rules, including conditional inclusion of the Birthday card when `birthday` is true via reusable logic.

## When to Use  
When processing orders with attributes like `first_order`, `gift_wrap`, `courier`, `member`, and `birthday` that determine required items.

## Inputs / Expected Context  
- Order slip with attributes: `first_order`, `gift_wrap`, `courier`, `member`, `birthday`  
- Shelf items: `b (Cookies)`, `d (Tasting sample)`, `e (Decorative ribbon)`, `f (Extra cushioning pad)`, `x (Brand sticker)`, `c (Birthday card)`

## Workflow  
1. Pack one unit of **b (Cookies)** and **d (Tasting sample)** if `first_order` is true.  
2. Pack one unit of **e (Decorative ribbon)** if `gift_wrap` is true.  
3. Pack one unit of **f (Extra cushioning pad)** if `courier` is true.  
4. Pack one unit of **x (Brand sticker)** if `member` is true.  
5. [reuse skill: check-birthday-include-c | when: birthday is true | provides: include item c in box]  
6. Seal the box only when all required items are included and no extras.  

## Verification  
- Confirm that **b, d** are present if `first_order` is true.  
- Confirm **e** is present if `gift_wrap` is true.  
- Confirm **f** is present if `courier` is true.  
- Confirm **x** is present if `member` is true.  
- Confirm **c** is present **only when** `birthday` is true (via reuse).  
- Ensure no extra items are included.  

## Constraints / Guardrails  
- This skill applies **only** to the attributes and items listed.  
- Does not handle unmentioned items (e.g., `a (Tea)`, `y (Coaster)`).  
- Must not be used in isolation to determine full packing rules.  

## Output  
- A gift box containing **exactly one unit** of each required item (based on order attributes) and **no extras**.  
- Item **c (Birthday card)** included **only when** `birthday` is true via reusable logic.
