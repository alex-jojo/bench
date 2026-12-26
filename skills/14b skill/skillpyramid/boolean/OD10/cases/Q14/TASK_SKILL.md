# Structured Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially checking three conditions composed of six binary facts (a-f). The first true condition determines the promotion.

## Possible Strategies
1. Parse order data into binary facts (a-f)
2. Evaluate conditions in order using fact combinations
3. Select the first applicable promotion or default

## Retrieved Lessons
- **structured-promotion-evaluation**: Conditions must use all six facts without overlap, with the first true condition dictating the promotion.
- **structured-promotion-evaluation-pattern**: Conditions must be logically disjoint and evaluated in sequence, with promotion priority determined by evaluation order.
- **OD-od10-h02**: Store-brand items (e) and weekend orders (f) may trigger "CNY 20 off" or "Free shipping" when both are true.
- **OD-od10-h18**: Conditions like (a AND b), (c AND d), (e AND f) map to promotions, with default "No promotion" if all conditions fail.

## Execution Checklist
1. **Parse Facts**:
   - a = First order (prior_completed_orders = 0) → TRUE
   - b = Membership is "Member" → TRUE
   - c = Order placed via app → TRUE
   - d = Subtotal ≥ CNY 200 → TRUE (218)
   - e = Includes store-brand item → TRUE
   - f = Order on weekend → FALSE (Wednesday)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: (a AND b) → TRUE (first order and member)
   - **Condition 2**: (c AND d) → TRUE (app order and subtotal ≥ 200)
   - **Condition 3**: (e AND f) → FALSE (store-brand item but not weekend)

3. **Select Promotion**:
   - First true condition is (a AND b) → Promotion: **"Double points"**

4. **Verify**:
   - All six facts used exactly once across conditions
   - Evaluation order strictly followed
   - Promotion mapping consistent with condition logic

## Cautions
- Ensure each fact is used exactly once across conditions
- Verify condition evaluation order strictly (e.g., weekend orders may override other rules)
- Avoid assuming promotion-label mappings not explicitly defined in the task
- If all conditions are false, default to "No promotion"

Current observations and environment feedback always override this skill.