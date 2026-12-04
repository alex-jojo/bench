# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based classification of promotions based on order metadata and condition priority

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), selecting the first matching promotion. If none match, apply the default promotion. Conditions are evaluated in sequence, and each fact is used exactly once across conditions.

## Retrieved Lessons
- **OD-od04-h04**: Fact parsing and condition evaluation patterns show that conditions like `a AND d` (first order + subtotal ≥ 200) map to "CNY 20 off".
- **OD-od04-h18**: Default promotion applies when all three conditions are false, confirmed by cases where no facts meet any condition.
- **OD-od04-h07**: Subtotal and membership status correlation suggests `d` (subtotal ≥ CNY 200) may map to "Free shipping" if evaluated first.

## Execution Checklist
1. Parse the order into boolean values for a-f:
   - a: `prior_completed_orders == 0` (true)
   - b: `membership_status == "Member"` (true)
   - c: `order_channel == "App"` (true)
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (true)
   - e: `product_brands == "Includes a store-brand item"` (true)
   - f: `order_day == "Saturday"` (true)

2. Evaluate conditions in sequence:
   - **Condition 1**: `a AND d` (first order + subtotal ≥ 200) → true
   - **Condition 2**: `b AND c AND e` (member + app + store-brand item) → true
   - **Condition 3**: `e OR f` (store-brand item or Saturday) → true

3. Select the first matching promotion:
   - If Condition 1 is true, apply **"CNY 20 off"**.
   - If Condition 2 is true, apply **"Double points"**.
   - If Condition 3 is true, apply **"Free shipping"**.
   - If all conditions are false, apply **"No promotion"**.

## Cautions
- **Condition ordering is critical**: Must follow the specified evaluation sequence (Condition 1 → Condition 2 → Condition 3).
- **Default promotion**: Only applied when all three conditions are false.
- **Fact uniqueness**: Each of the six facts (a-f) must be used exactly once across the three conditions.
- **Ambiguity in condition structure**: The exact mapping of facts to conditions is not fully determined by the provided examples, requiring reliance on the priority of conditions as defined in the task structure.

Current observations and environment feedback always override this skill.