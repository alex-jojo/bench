# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate a sequence of ordered conditions (each defined by specific fact combinations) to determine the first applicable promotion, defaulting to "No promotion" if none apply.

## Possible Strategies
Evaluate conditions in the predefined order using the six order facts (a-f). Apply the first matching promotion label or default if all conditions are false.

## Retrieved Lessons
- **ordered-condition-promotion-evaluation**: Conditions are evaluated sequentially, with the first true condition determining the promotion. Default applies only if all conditions are explicitly false.
- **OD-od02-h13**: Conditions likely include `a AND b` (first order + member → "Double points"), `d AND e` (subtotal ≥200 + store-brand → "CNY 20 off"), and `c AND f` (App + weekend → "Free shipping").
- **OD-od02-h08**: Confirmed that when `c` (App) is false, even if `e` and `f` are true, no promotion applies unless other conditions are met.

## Execution Checklist
1. **Parse Order Facts**:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands includes store-brand (true)
   - f = order_day is Saturday/Sunday (true)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: `a AND b` → "Double points" (a and b are true → apply this promotion immediately)
   - **Condition 2**: `d AND e` → "CNY 20 off" (d is false → skip)
   - **Condition 3**: `c AND f` → "Free shipping" (c and f are true but Condition 1 already applied)

3. **Default**:
   - If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict sequence. Do not assume later conditions if an earlier one is true.
- Ensure facts are mapped correctly to conditions without overlap (e.g., `a` and `b` are used only in Condition 1).
- If the environment feedback contradicts this logic (e.g., "No promotion" when `a AND b` is true), re-evaluate the condition ordering or verify if additional constraints (e.g., `c` or `d`) are required.

Current observations and environment feedback always override this skill.