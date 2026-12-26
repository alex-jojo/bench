# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered logical conditions to select the first applicable promotion from a set of four options, with a fallback to "No promotion" if all conditions fail.

## Possible Strategies
1. Map order metadata to the six factual predicates (a-f)
2. Evaluate three ordered logical conditions in sequence, checking if any are true
3. Apply the promotion associated with the first true condition
4. If all conditions are false, apply the default "No promotion"

## Retrieved Lessons
- From **OD-od06-h15**: When `f` (weekend order) is true, "Free shipping" applies even if other conditions like `d AND e` might also be true. The order of evaluation determines the outcome.
- From **OD-od06-h13**: When `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are both true, "CNY 20 off" applies, but this requires that these facts are part of a condition that evaluates after earlier conditions (like `f`) are false.
- From **promotion-condition-evaluation**: The default "No promotion" only applies when all three conditions are explicitly false. The order of conditions is critical.

## Execution Checklist
1. **Parse order metadata**:
   - `a` = prior_completed_orders == 0 → false (2 orders)
   - `b` = membership_status == "Member" → false ("Regular customer")
   - `c` = order_channel == "App" → true
   - `d` = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 → false (86 CNY)
   - `e` = product_brands contains "store-brand" → false ("Third-party brands only")
   - `f` = order_day is Saturday/Sunday → true

2. **Evaluate conditions in order**:
   - **Condition 1**: Check if `f` is true → true. Apply "Free shipping".
   - **Condition 2**: Check if `c AND d` is true → false (d is false).
   - **Condition 3**: Check if `b AND e` is true → false (both are false).

3. **Apply promotion**:
   - Since the first condition (`f`) is true, apply "Free shipping" without evaluating later conditions.

## Cautions
- The order of conditions is critical. Earlier conditions override later ones.
- The exact mapping of facts to conditions may vary between instances, but the feedback rules out incorrect labels.
- If `f` is true, "Free shipping" is prioritized over other promotions, even if other conditions might also be true.

Current observations and environment feedback always override this skill.