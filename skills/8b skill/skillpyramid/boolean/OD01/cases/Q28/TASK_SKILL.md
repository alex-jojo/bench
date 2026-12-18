# Evaluate Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's conditions using a sequential evaluation of facts d (subtotal ≥200), e (store-brand), and f (weekend), with a default fallback if none apply.

## Possible Strategies
1. Check if the merchandise subtotal before discounts and shipping is at least CNY 200 (fact d).
2. If d is false, check if the order includes a store-brand item (fact e).
3. If e is false, check if the order was placed on a weekend (fact f).
4. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **od-od01-h10**: Prioritize "Double points" for first-time app users with subtotal ≥200.
- **evaluate-promotion-conditions**: Use sequential evaluation of d → e → f to determine promotions.

## Execution Checklist
- **Check fact d**: Merchandise subtotal is CNY 218 (≥200) → **True**.
- **Check fact e**: Order includes a store-brand item → **True**.
- **Check fact f**: Order placed on Saturday → **True**.
- **Apply promotion**: Since d is true, apply "CNY 20 off" (from evaluate-promotion-conditions). However, if the conditions are a (first order), c (app), and d (subtotal ≥200), apply "Double points" (from od-od01-h10).

## Cautions
- Ensure the condition order (d → e → f) aligns with the task's requirements.
- Verify that the three conditions are correctly selected from the six facts (a, b, c, d, e, f) without overlap.
- If a, c, and d are true, prioritize "Double points" over other conditions.