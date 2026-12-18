---
name: gift-box-packing-rules
description: |
  Unified rules for selecting gift box items based on order attributes
---

# Gift Box Packing Rules

## Purpose
Determines which items to include in a gift box based on order attributes like membership, first-time purchase, gift wrapping, and delivery method.

## When to Use
- When packing a gift box for an order with specified attributes
- When verifying item inclusion conditions for multiple order profiles

## Inputs / Expected Context
- `birthday` (boolean): Whether the order is for a birthday
- `member` (boolean): Whether the customer is a store member
- `first_order` (boolean): Whether this is the customer's first purchase
- `gift_wrap` (boolean): Whether gift wrapping is requested
- `courier` (boolean): Whether delivery is via courier

## Workflow
1. **Always include**:
   - `f` (Extra cushioning pad) if `courier` is true or always required
   - `x` (Brand sticker) if `member` is true or `first_order` is true
   - `y` (Coaster) if `member` is true or `first_order` is true

2. **Conditional inclusions**:
   - `a` (Tea) if `member` is true, `first_order` is true, or `first_order` is false (R04)
   - `b` (Cookies) if `first_order` is true, `member` is true, or `first_order` is false (R04)
   - `c` (Birthday card) if `birthday` is true
   - `d` (Tasting sample) if `gift_wrap` is true or `first_order` is true
   - `e` (Decorative ribbon) if `gift_wrap` is true or `first_order` is true
   - `f` (Extra cushioning pad) if `courier` is true (confirmed in R03, R08, R10, R14, R18, R19)
   - `x` (Brand sticker) if `member` is true or `first_order` is true
   - `y` (Coaster) if `member` is true or `first_order` is true

3. **Avoid**:
   - `e` (Ribbon) when `gift_wrap` is false (R03, R04)
   - `x` (Sticker) when `gift_wrap` is false (R07)
   - `y` (Coaster) when `gift_wrap` is false (R09)

4. **Seal** only when the box contains exactly the required items (no extras, no omissions).

## Verification
- Check if all required items are included based on the order attributes
- Ensure no unnecessary items are packed
- Confirm the box contains exactly one unit of each required item

## Constraints / Guardrails
- Rules may conflict across profiles (e.g., `f` is always required in some cases)
- Some conditions are untested (e.g., `y` when `courier` is true)
- `c` (Birthday card) is required when `birthday` is true (confirmed in R04, R16)
- `e` (Ribbon) is never required when `gift_wrap` is false (R03, R04)

## Output
- A sealed box containing exactly the required items based on the order attributes
- No extra or missing items
