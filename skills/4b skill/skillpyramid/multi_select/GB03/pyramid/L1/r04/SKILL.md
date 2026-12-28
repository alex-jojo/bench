---
name: multi-select-gb03-r04
description: |
  When to use multi-select-gb03-r04.
---

# Gift Packing for Birthday with Gift Wrap and Courier Delivery

## Purpose
A reusable capability to pack items for birthday orders with gift wrap and courier delivery.

## When to Use
- When the order has `birthday: true`, `gift_wrap: true`, and `courier: true`.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `courier`: Boolean value indicating if courier delivery is selected.

## Workflow
1. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c (Birthday card)]  
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
3. **Pack** `f` (Extra cushioning pad) if `courier` is true.  
4. **Seal** only after confirming the box contains exactly one unit of each required item and no others.  

## Verification
- Confirm the box contains exactly one unit of `c` (Birthday card) when `birthday` is true.  
- Ensure `e` is packed only when `gift_wrap` is true.  
- Ensure `f` is packed only when `courier` is true.  
- Verify the sealed box contains no extra items beyond required packaging.  

## Constraints / Guardrails
- Only applies when `birthday` is true.  
- Does not interfere with other packing rules (e.g., `gift_wrap`, `courier`).  
- Assumes no conflicting conditions override this rule.  

## Output
A box containing exactly one unit of `c` (Birthday card), `e` (Decorative ribbon) if `gift_wrap` is true, and `f` (Extra cushioning pad) if `courier` is true, sealed properly.
