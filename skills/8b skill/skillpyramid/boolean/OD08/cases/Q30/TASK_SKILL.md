# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions and facts, using the first true condition or default.

## Possible Strategies
Evaluate the order's facts (a, b, c, d, e, f) against the three conditions in sequence. The first true condition determines the promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od08-h17**: Rules out "Double points" as the correct promotion.
- **OD-od08-h02**: Prioritizes conditions involving app (c) and subtotal (d) for promotions like "CNY 20 off".
- **OD-od08-h04**: Confirms that a store-brand item (e) triggers a promotion, overriding "No promotion".
- **OD-od08-h07**: Highlights that subtotal thresholds (d) and store-brand items (e) are key for promotions like "CNY 20 off" or "Free shipping".

## Execution Checklist
1. **Identify true facts**: 
   - `b` (Membership: Member) = true
   - `c` (App: App) = true
   - `e` (Store-brand item: Includes a store-brand item) = true
   - `f` (Saturday: Saturday) = true
   - `d` (Subtotal ≥200: 86) = false
   - `a` (First order: 2 prior orders) = false

2. **Evaluate conditions in order**:
   - **Condition 1**: Check if `(b and c)` (Membership and app) is true. Both are true, but "Double points" is ruled out.
   - **Condition 2**: Check if `(d and e)` (Subtotal ≥200 and store-brand item). `d` is false, so this condition fails.
   - **Condition 3**: Check if `f` (Saturday) is true. `f` is true, triggering "Free shipping".

3. **Select promotion**:
   - Since "Double points" is invalid and "CNY 20 off" requires `d` (false), the correct promotion is **"Free shipping"**.

## Cautions
- Feedback overrides assumptions. If "Free shipping" is later ruled out, revert to the default "No promotion".
- Ensure condition order aligns with the problem's structure (e.g., prioritize `f` over `e` if conditions are ordered differently).
- Verify that all six facts are used exactly once across the three conditions.