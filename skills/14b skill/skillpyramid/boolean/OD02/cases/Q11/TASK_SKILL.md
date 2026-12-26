# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using the six facts (a-f) to determine the first applicable promotion, defaulting to "No promotion" if none match.

## Possible Strategies
Evaluate conditions in strict order, applying the first true condition. Use the following prioritized logic based on retrieved examples:
1. Check if `a AND d` (first order + subtotal ≥ 200) applies → "CNY 20 off"
2. If not, check if `e AND f` (store-brand item + weekend) applies → "Free shipping"
3. If not, check if `b AND c` (member + app) applies → "Double points"
4. If all false, apply "No promotion"

## Retrieved Lessons
- From **OD-od02-h07**: When `a AND d` are true, "CNY 20 off" applies and overrides other conditions.
- From **OD-od02-h14**: When `e AND d` are true, "Double points" may apply, but this case shows `a AND d` takes precedence.
- From **ordered-condition-promotion-evaluation**: Conditions must be evaluated in strict order, with each of the six facts used exactly once across conditions.

## Execution Checklist
1. **Check Condition 1**: Confirm `a` (prior_completed_orders = 0) and `d` (subtotal ≥ 200) are both true.
   - If true, apply **"CNY 20 off"** and stop.
2. **Check Condition 2**: If Condition 1 is false, confirm `e` (store-brand item) and `f` (Saturday/Sunday) are both true.
   - If true, apply **"Free shipping"** and stop.
3. **Check Condition 3**: If Conditions 1-2 are false, confirm `b` (Member) and `c` (App) are both true.
   - If true, apply **"Double points"** and stop.
4. **Default**: If all conditions are false, apply **"No promotion"**.

## Cautions
- Conditions must be evaluated in the exact order specified (Condition 1 → 2 → 3).
- The six facts (a-f) must be used exactly once across the three conditions (no overlaps or omissions).
- Environment feedback may override assumptions about condition mappings (e.g., "Double points" might not apply to `b AND c` in all cases).
- Avoid assuming conditions based on partial facts (e.g., `d` alone does not trigger a promotion without `a` or `e`).

Current observations and environment feedback always override this skill.