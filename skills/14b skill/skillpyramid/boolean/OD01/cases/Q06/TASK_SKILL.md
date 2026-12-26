# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the first applicable promotion from four options ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions, each with unique fact combinations.

## Possible Strategies
1. Parse order data into binary facts a-f
2. Evaluate conditions in sequence using fact combinations
3. Select first matching promotion label

## Retrieved Lessons
- **evaluate-ordered-promotion-conditions**: Provides abstract framework for sequential condition evaluation. Conditions must be evaluated in strict order, with default applied only when all three conditions are explicitly false.
- **OD-od01-h01**: Demonstrates that when merchandise subtotal ≥ CNY 200 (d) and order includes store-brand item (e), "Free shipping" is the first applicable condition.
- **OD-od01-h13**: Shows that "CNY 20 off" applies when order is placed through app (c) AND subtotal ≥ CNY 200 (d).

## Execution Checklist
1. **Parse order data**:
   - a = prior_completed_orders == 0 → TRUE
   - b = membership_status == "Member" → FALSE (Regular customer)
   - c = order_channel == "App" → FALSE (Website)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 → TRUE (218)
   - e = product_brands includes store-brand item → TRUE
   - f = order_day is Saturday/Sunday → FALSE (Wednesday)

2. **Evaluate conditions in order**:
   - **Condition 1**: If d AND e are TRUE → Apply "Free shipping" (from OD-od01-h01)
   - **Condition 2**: If c AND d are TRUE → Apply "CNY 20 off" (from OD-od01-h13)
   - **Condition 3**: If a OR f is TRUE → Apply "Double points" (from OD-od01-h09)

3. **Default**: If all conditions are false → Apply "No promotion"

## Cautions
- Ensure fact-to-condition mapping aligns with task structure; default case requires explicit handling.
- Avoid assumptions about untested promotion rules.
- If condition order is ambiguous, prioritize promotions based on explicit order of conditions as defined in the task.

Current observations and environment feedback always override this skill.