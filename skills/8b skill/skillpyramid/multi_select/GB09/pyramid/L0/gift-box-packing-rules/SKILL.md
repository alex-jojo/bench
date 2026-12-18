---
name: gift-box-packing-rules
description: |
  Unified gift box packing rules based on order attributes with resolved and unresolved conditions
---

# Gift Box Packing Rules

## Purpose
Defines item inclusion criteria for gift boxes based on order attributes (birthday, gift_wrap, first_order, courier, member) with resolved and unresolved conditions.

## When to Use
- When packing a gift box for an order with known attributes
- When resolving item inclusion conflicts across profiles

## Inputs / Expected Context
- Order attributes: birthday, gift_wrap, first_order, courier, member
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. **Birthday card (c):** Required if `birthday` is true (confirmed across R03, R10, R14)
2. **Decorative ribbon (e) & Coaster (y):** Required if `gift_wrap` is true (confirmed in R04, R05, R10, R14)
3. **Extra cushioning pad (f):** Required if `courier` is true (confirmed in R01, R09, R15)
4. **Cookies (b) & Tea (a):** Required if `first_order` is true (confirmed in R02, R05, R08, R15)
5. **Brand sticker (x):** Required if `member` is true (confirmed in R12, R15)
6. **Tasting sample (d):** Required if `gift_wrap` is true (confirmed in R02, R10) but untested for other conditions
7. **Unresolved items:** 
   - `d` may require `gift_wrap` true (confirmed)
   - `e` and `y` require `gift_wrap` true (confirmed)
   - `x` requires `member` true (confirmed)
   - `a` and `b` require `first_order` true (confirmed)
   - `f` requires `courier` true (confirmed)
   - `c` requires `birthday` true (confirmed)
   - `y` and `e` may have untested conditions (R04 failure suggests dependency on `gift_wrap`)

## Verification
- Confirm box contains exactly required items (no extras, no omissions)
- Validate against historical trajectories for attribute-specific rules
- Check for unresolved conditions using attribute combinations

## Constraints / Guardrails
- No item is required unless explicitly stated
- Unresolved conditions require further testing
- Conflicting evidence (e.g., R04 failure) indicates dependency on specific attributes
- Always verify against the latest attribute combinations

## Output
- Sealed box with exactly the required items based on order attributes
- Documentation of resolved and unresolved conditions
