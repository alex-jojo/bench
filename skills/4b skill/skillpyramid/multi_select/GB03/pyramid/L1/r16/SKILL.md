---
name: multi-select-gb03-r16
description: |
  Gift packing for first order with courier delivery, including conditional reuse of birthday card packing
---

# Gift Packing for First Order with Courier Delivery

## Purpose
Packs essential items for first orders with courier delivery, including conditional packing of birthday card via reusable skill

## When to Use
- When order has `first_order: true` and `courier: true`
- When `birthday: true` requires additional packing of birthday card

## Inputs / Expected Context
- `first_order`: Boolean indicating first purchase
- `courier`: Boolean indicating courier delivery
- `birthday`: Boolean indicating birthday occasion
- `gift_wrap`: Boolean indicating gift wrapping preference
- `member`: Boolean indicating store membership

## Workflow
1. Pack item `a` (Tea) if `first_order` is true
2. Pack item `b` (Cookies) if `first_order` is true
3. Pack item `d` (Tasting sample) if `courier` is true
4. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c]
5. Seal box after all required items are packed

## Verification
- Confirm exactly one unit of `a`, `b`, `d` when `first_order` and `courier` are true
- Verify `c` is present only when `birthday` is true
- Ensure no extra items are packed beyond required conditions

## Constraints / Guardrails
- Only packs `c` when `birthday` is true, even if `gift_wrap` is false
- Does not interfere with other packing rules (e.g., member status)
- Assumes no conflicting conditions override birthday card requirement

## Output
Box containing:
- `a` (Tea) if first_order is true
- `b` (Cookies) if first_order is true
- `d` (Tasting sample) if courier is true
- `c` (Birthday card) if birthday is true
- No extra items beyond required conditions
