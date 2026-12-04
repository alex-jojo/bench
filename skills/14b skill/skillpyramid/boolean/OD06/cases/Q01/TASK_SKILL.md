# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from four options based on a prioritized evaluation of three conditions using six available facts

## Possible Strategies
Evaluate conditions in priority order using the shared framework, checking for the first true condition that matches the order facts

## Retrieved Lessons
- OD-od06-h12: Free shipping for subtotal ≥200 AND store-brand items
- od-od06-h05: Free shipping for Member + weekend orders
- od-od06-h16: Free shipping for store-brand items AND weekend orders
- free-shipping-for-app-store-brand: Free shipping for app placement AND store-brand items
- OD-od06-h07: Free shipping for app placement AND subtotal ≥200
- OD-od06-h14: Store-brand items trigger free shipping via third condition

## Execution Checklist
1. Identify which of the six facts apply to the order:
   - a: First order (true)
   - b: Member (true)
   - c: App placement (false)
   - d: Subtotal ≥200 (true)
   - e: Store-brand item (false)
   - f: Weekend order (true)

2. Evaluate conditions in priority order:
   - Condition 1: b AND f → "Free shipping" (Member + weekend)
   - Condition 2: b AND d → "CNY 20 off" (Member + subtotal ≥200)
   - Condition 3: a AND d AND e → "Double points" (first order + subtotal ≥200 + store-brand item)

3. Apply the first true condition or default to "No promotion" if all conditions fail

## Cautions
- Condition ordering is critical - the first true condition determines the promotion
- Must ensure each of the six facts is used exactly once across the three conditions
- Default "No promotion" applies only if all conditions are false
- The order channel (c) is false in this case, so app-specific conditions do not apply
- Store-brand item (e) is false, so conditions requiring e will fail

Current observations and environment feedback always override this skill.