---
name: pack-a-b-f-for-gift-wrap
description: |
  Pack Tea (a), Cookies (b), and Extra cushioning pad (f) when gift_wrap is true
---

# Pack Tea, Cookies, and Extra Cushioning for Gift Wrap

## Purpose
Pack the essential items for gift wrapping: Tea, Cookies, and Extra cushioning pad when the `gift_wrap` attribute is true.

## When to Use
- When `gift_wrap` is true and the box is being prepared for sealing.

## Inputs / Expected Context
- `gift_wrap` attribute must be true.
- The box is empty or contains only required items.

## Workflow
1. **Check** if `gift_wrap` is true.
2. **Pack** item `a` (Tea) if `gift_wrap` is true.
3. **Pack** item `b` (Cookies) if `gift_wrap` is true.
4. **Pack** item `f` (Extra cushioning pad) if `gift_wrap` is true.
5. **Seal** the box only after confirming exactly these three items are included and no extras are present.

## Verification
- Confirm the box contains exactly one unit of `a`, `b`, and `f` when `gift_wrap` is true.
- Ensure no other items are present unless explicitly required by other attributes (e.g., `birthday`, `courier`).

## Constraints / Guardrails
- This operation is **only** valid when `gift_wrap` is true.
- Other items (e.g., `c`, `e`, `x`, `y`, `d`) are handled by separate rules and should not be included here.
- This skill does **not** account for exceptions or additional conditions (e.g., `first_order`, `member`).

## Output
- A sealed box containing exactly `a`, `b`, and `f` when `gift_wrap` is true.

[reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: core gift wrapping items]
