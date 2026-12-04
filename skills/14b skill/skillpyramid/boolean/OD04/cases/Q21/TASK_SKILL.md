# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label based on sequential evaluation of three fact-based conditions, with the first true condition overriding the default.

## Possible Strategies
Evaluate three conditions in order using the six binary facts (a-f). Each fact is used exactly once across conditions. If none of the conditions are met, apply the default "No promotion".

## Retrieved Lessons
- **ordered-condition-evaluation-for-promotion-assignment**: Provides the core logic for sequential condition evaluation. Conditions must be checked in predefined order, with the first true condition overriding the default.
- **OD-od04-h02**: Demonstrates that when a (first order) and d (subtotal ≥ 200) are true, "CNY 20 off" applies. However, in this case, a is false.
- **OD-od04-h10**: Suggests that combinations like b (member), c (app), and e (store-brand) can trigger "Double points", but in this case, b and e are false.
- **OD-od04-h05**: Confirms that if all conditions fail, the default "No promotion" applies. However, this case may trigger a condition involving c (app) and f (Saturday).

## Execution Checklist
1. **Parse Order Facts**:
   - a: `prior_completed_orders == 0` → False (value is 2)
   - b: `membership_status == "Member"` → False ("Regular customer")
   - c: `order_channel == "App"` → True
   - d: `merchandise_subtotal >= 200` → True (218)
   - e: `product_brands == "Store-brand"` → False ("Third-party brands only")
   - f: `order_day == Saturday/Sunday` → True

2. **Evaluate Conditions in Order**:
   - **Condition 1**: `a AND d` (First order + subtotal ≥ 200) → False (a is false)
   - **Condition 2**: `b AND e` (Member + store-brand item) → False (b and e are false)
   - **Condition 3**: `c AND f` (App + weekend order) → True (c and f are true)

3. **Select Promotion**:
   - The first true condition (`c AND f`) applies. Based on retrieved skill patterns, this likely maps to **"Free shipping"**.

4. **Default**:
   - If all conditions were false, apply **"No promotion"**.

## Cautions
- Ensure each of the six facts is used exactly once across the three conditions.
- The order of conditions is critical for evaluation.
- If conditions are not explicitly defined, rely on patterns from historical cases (e.g., `c AND f` → "Free shipping").
- The default "No promotion" should only be used when all conditions are false.

Current observations and environment feedback always override this skill.