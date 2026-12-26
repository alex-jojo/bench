# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion label based on a fixed priority of three fact-based conditions, with the first true condition overriding the default.

## Possible Strategies
Evaluate three conditions in order using the six binary facts (a-f), where each fact is used exactly once across conditions. The conditions are structured as:
1. **Condition 1**: `a AND d` (first order + subtotal ≥ CNY 200) → "CNY 20 off"
2. **Condition 2**: `b AND e` (member + store-brand item) → "Double points"
3. **Condition 3**: `c AND f` (app + weekend order) → "Free shipping"

If none apply, use the default "No promotion".

## Retrieved Lessons
- **ordered-condition-evaluation-for-promotion-assignment**: Sequential evaluation of conditions with first-match logic.
- **OD-od04-h18**: Default to "No promotion" when all conditions fail.
- **OD-od04-h05**: Conditions like `c AND d` or `e AND f` may be tested in other cases.

## Execution Checklist
1. **Check Condition 1**: Is `a` (first order) true AND `d` (subtotal ≥ CNY 200) true?
   - For this order: `a = false` (prior orders = 2), `d = false` (subtotal = 86) → Condition 1 **false**.
2. **Check Condition 2**: Is `b` (member) true AND `e` (store-brand item) true?
   - For this order: `b = false` (regular customer), `e = false` (third-party brands) → Condition 2 **false**.
3. **Check Condition 3**: Is `c` (app) true AND `f` (Saturday/Sunday) true?
   - For this order: `c = true` (app), `f = true` (Saturday) → Condition 3 **true**.
4. **Apply Promotion**: Since Condition 3 is true, apply **"Free shipping"**.

## Cautions
- Ensure the six facts are used exactly once across conditions (no overlaps or omissions).
- Default to "No promotion" **only** when all three conditions are false.
- The order of condition evaluation is critical; do not skip or reorder conditions.

Current observations and environment feedback always override this skill.