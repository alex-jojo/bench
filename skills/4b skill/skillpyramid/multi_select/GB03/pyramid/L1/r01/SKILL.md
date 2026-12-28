---
name: multi-select-gb03-r01
description: |
  Gift Packing Skill for Profile-01
---

# Gift Packing Skill for Profile-01

## Applicability
- **a (Tea)**: Required when `birthday` is true and `gift_wrap` is false.  
- **b (Cookies)**: Required when `birthday` is true and `gift_wrap` is false.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Not required.  
- **e (Decorative ribbon)**: Not required.  
- **f (Extra cushioning pad)**: Not required.  
- **x (Brand sticker)**: Not required.  
- **y (Coaster)**: Not required.  

## Packing and Sealing Procedure
1. **Pack** `a` and `b` based on the order attributes (`birthday: true`, `gift_wrap: false`).  
2. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c]  
3. **Seal** the box only after confirming it contains exactly one unit of `a`, `b`, and `c` with no other items.  

## Unresolved Uncertainty
- The inclusion of `d`, `e`, or `y` in the box may depend on untested scenarios (e.g., `gift_wrap: true` or `member: true`), but no evidence confirms this in the provided trajectory.  
- The policy for `f`, `x`, or `y` remains unverified due to lack of conflicting examples.

## Purpose
A gift packing skill that incorporates a reusable birthday card packing operation for specific order conditions.

## When to Use
- When the order has `birthday: true` and `gift_wrap: false`, requiring tea, cookies, and a birthday card.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value (optional, but relevant for other conditions).
- `member`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. Check if `birthday` is true and `gift_wrap` is false.
2. If conditions are met, **pack** item `a` (Tea) and `b` (Cookies).
3. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c]
4. Confirm the box contains exactly one unit of `a`, `b`, and `c` before sealing.

## Verification
- Confirm the box contains exactly one unit of `a`, `b`, and `c` when `birthday` is true and `gift_wrap` is false.
- Ensure `c` is only packed when `birthday` is true.

## Constraints / Guardrails
- Only applies when `birthday` is true and `gift_wrap` is false.
- Does not interfere with other packing rules (e.g., `member`, `first_order`).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `a` (Tea), `b` (Cookies), and `c` (Birthday card) when `birthday` is true and `gift_wrap` is false, and no other items.
