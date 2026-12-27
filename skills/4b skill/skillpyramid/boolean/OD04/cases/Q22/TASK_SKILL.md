# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order conditions and defaults.

## Possible Strategies
Evaluate three ordered conditions in sequence. Apply the first true condition's promotion; otherwise, use the default "No promotion".

## Retrieved Lessons
- OD-od04-h01: Checks first-order status (a) first.
- OD-od04-h03: Evaluates app (c) and weekend (f) conditions.
- OD-od04-h16: Uses three conditions (f and not d, c and not e, b or c) for promotion logic.

## Execution Checklist
1. **Check first-order status (a):**  
   - If `a = true` (prior_completed_orders = 0), apply **"Double points"**.  
   - Else, proceed to next condition.

2. **Check app and store-brand item condition (c and not e):**  
   - If `c = true` (order via app) **and** `e = false` (no store-brand item), apply **"CNY 20 off"**.  
   - Else, proceed to next condition.

3. **Check weekend and subtotal condition (f and not d):**  
   - If `f = true` (order on Saturday/Sunday) **and** `d = false` (subtotal < CNY 200), apply **"Free shipping"**.  
   - Else, proceed to default.

4. **Default ("No promotion"):**  
   - If none of the above conditions are met, apply **"No promotion"**.

## Cautions
- Conditions must be evaluated in strict order: a → (c and not e) → (f and not d).  
- Ensure all six facts (a-f) are used exactly once across conditions.  
- Verify that "Double points" is only applied when a = true.  
- Confirm "Free shipping" and "CNY 20 off" are applied only when a = false.  
- The default applies only when all three conditions are false.  

Current observations and environment feedback always override this skill.