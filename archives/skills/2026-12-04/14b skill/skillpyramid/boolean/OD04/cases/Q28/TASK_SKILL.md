# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using all six facts exactly once to select the correct promotion label from ["Double points", "CNY 20 off", "Free shipping", "No promotion"].

## Possible Strategies
1. Parse order facts into variables a-f
2. Construct three conditions using all six facts exactly once
3. Evaluate conditions in order, applying the first true condition
4. Use default "No promotion" if all conditions are false

## Retrieved Lessons
- **OD-od04-h02** shows that if a (first order) AND d (subtotal ≥200) are true, apply "CNY 20 off".
- **OD-od04-h18** confirms that if no conditions are met, default to "No promotion".
- **OD-od04-h10** demonstrates that b (Member), c (App), and e (store-brand) together trigger "Double points".

## Execution Checklist
1. **Check a AND d**: If true, apply "CNY 20 off" (as in OD-od04-h02).
2. **Check b AND c AND e**: If true, apply "Double points" (as in OD-od04-h10).
3. **Check e OR f**: If true, apply "Free shipping" (if not already triggered).
4. **If all conditions false**: Apply default "No promotion" (as in OD-od04-h18).

## Cautions
- Ensure all six facts are used exactly once across conditions.
- Order of condition evaluation is critical for correct promotion selection.
- Default option is only used when all conditions are false.
- Membership status (b) being "Regular customer" explicitly makes fact b false.

Current observations and environment feedback always override this skill.