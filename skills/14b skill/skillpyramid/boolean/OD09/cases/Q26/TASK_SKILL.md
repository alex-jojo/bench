# Promotion Assignment via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate conditions in sequence using the six binary facts (a-f) about the order. Apply the first true condition's promotion. If no conditions are met, apply the default "No promotion".

## Retrieved Lessons
- **promotion-assignment-sequential-evaluation**: Provides the core logic for evaluating conditions in sequence.
- **OD-od09-h03**: Maps order facts to promotion criteria, showing that conditions like `a AND d` (first order + subtotal ≥ CNY200) can trigger "CNY 20 off".
- **OD-od09-h14**: Highlights that `b AND d` (Member + subtotal ≥ CNY200) triggers "CNY 20 off".
- **OD-od09-h15**: Demonstrates that `a AND c AND e` (first order + app + store-brand item) triggers "Double points".
- **OD-od09-h11**: Confirms that `b AND d` (Member + subtotal ≥ CNY200) triggers "Double points" in some cases.
- **OD-od09-h12**: Rules out "CNY 20 off" when `b` is true but `d` is false, suggesting membership alone may trigger "Double points".

## Execution Checklist
1. Parse the order facts into the six binary variables:
   - a: Is this the customer's first order? (prior_completed_orders = 0)
   - b: Is membership status "Member"? (membership_status = "Member")
   - c: Was the order placed through the app? (order_channel = "App")
   - d: Is merchandise subtotal ≥ CNY200? (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200)
   - e: Does the order include a store-brand item? (product_brands = "Includes a store-brand item")
   - f: Was the order placed on Saturday or Sunday? (order_day = "Saturday" or "Sunday")

2. Evaluate the three ordered conditions in sequence:
   - **Condition 1**: `a AND d` → "CNY 20 off" (from OD-od09-h03)
   - **Condition 2**: `b AND d` → "CNY 20 off" (from OD-od09-h14)
   - **Condition 3**: `e AND f` → "Free shipping" (inferred from OD-od09-h03 and OD-od09-h15)

3. If no conditions are met, apply the default "No promotion".

## Cautions
- Ensure each fact is used exactly once across all conditions.
- Evaluation order strictly determines the outcome.
- Do not assume conditions not explicitly supported by the retrieved skills.
- Default is only applied when all three conditions are false.
- Membership status (`b`) and subtotal (`d`) are frequently tied to promotions, but their exact combinations may vary.

Current observations and environment feedback always override this skill.