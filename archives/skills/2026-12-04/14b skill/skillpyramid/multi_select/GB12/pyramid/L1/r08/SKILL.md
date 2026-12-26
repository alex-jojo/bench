---
name: multi-select-gb12-r08
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Integration
---

# Provisional Skill for Gift Box Packing with Birthday Card Integration

## Purpose  
Pack gift boxes with items a, b, d, f based on order attributes and delegate birthday card inclusion to a shared skill.

## When to Use  
When processing orders with attributes affecting items a (Tea), b (Cookies), d (Tasting sample), f (Extra cushioning pad), and potentially c (Birthday card) via reused logic.

## Inputs / Expected Context  
- Order slip with attributes: `first_order`, `member`, `courier`, `birthday`  
- Shelf items a, b, d, f available for packing  
- Access to `check-birthday-include-c` skill for birthday card logic  

## Workflow  
1. Pack one unit of item a (Tea) if `first_order` is true.  
2. Pack one unit of item b (Cookies) if `member` is true.  
3. Pack one unit of item d (Tasting sample) if `courier` is true.  
4. Pack one unit of item f (Extra cushioning pad) if `courier` is true.  
5. [reuse skill: check-birthday-include-c | when: birthday is true | provides: includes item c (Birthday card) if needed]  
6. Seal the box with `seal()` when all required items are included and no extraneous items are present.  

## Verification  
- Confirm items a, b, d, f are present based on their respective attribute conditions.  
- Verify item c (Birthday card) is present **only when** `birthday` is true (via reused skill logic).  
- Ensure no extraneous items are included in the box.  

## Constraints / Guardrails  
- This skill applies **only** to items a, b, d, f and their attribute dependencies.  
- Delegates birthday card logic to `check-birthday-include-c` skill exclusively.  
- Does not handle other items (e.g., e, x, y) or attributes (e.g., `gift_wrap`).  
- Must not be used in isolation to determine full packing rules.  

## Output  
- A gift box containing items a, b, d, f (as required by order attributes) and item c (if `birthday: true`).  
- Sealed box with exactly one unit of each required item and no extraneous items.
