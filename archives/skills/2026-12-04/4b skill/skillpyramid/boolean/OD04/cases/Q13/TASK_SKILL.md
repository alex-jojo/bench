# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the customer's first order status (a) is true. If so, apply "Double points".
2. If a is false, check if the customer is a Member (b). If true, apply "Double points".
3. If b is false, check if the order was placed via the app (c). If true, apply "CNY 20 off".
4. If c is false, check if the subtotal meets the threshold (d) or includes a store-brand item (e) or was placed on weekend (f). If any of these apply, apply the corresponding promotion.
5. If none of the conditions apply, default to "No promotion".

## Retrieved Lessons
- **FIRST-ORDER-PROMOTION**: Applies "Double points" if the customer's first order status (a) is true.
- **OD-od04-h20**: Applies "Free shipping" if the order was placed via the app (c) and includes a store-brand item (e).
- **OD-od04-h11**: Applies "Free shipping" if the order includes a store-brand item (e) and was placed on a weekend (f).

## Execution Checklist
1. Check if `a` (first order) is true:
   - If true, apply "Double points".
   - If false, proceed to check `b` (membership).
2. Check if `b` (membership is Member) is true:
   - If true, apply "Double points".
   - If false, proceed to check `c` (app usage).
3. Check if `c` (order placed via app) is true:
   - If true, apply "CNY 20 off".
   - If false, proceed to check `d` (subtotal ≥200) or `e` (store-brand item) or `f` (weekend).
4. Check if `d` (subtotal ≥200) is true:
   - If true, apply "CNY 20 off".
   - If false, check `e` (store-brand item).
5. Check if `e` (store-brand item) is true:
   - If true, apply "Free shipping".
   - If false, check `f` (weekend).
6. Check if `f` (weekend) is true:
   - If true, apply "Free shipping".
   - If false, default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order: a → b → c → d → e → f.
- "Double points" takes precedence over other promotions if a or b applies.
- "Free shipping" applies only if specific combinations of e and f are met.
- Default "No promotion" applies only when all conditions are false.
- Current observations and environment feedback always override this skill.