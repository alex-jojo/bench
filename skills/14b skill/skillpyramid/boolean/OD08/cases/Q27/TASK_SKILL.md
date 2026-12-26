# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six structured facts (a-f) to determine the first applicable promotion, with a default fallback if no conditions match.

## Possible Strategies
1. Parse order facts into binary variables (a-f)
2. Evaluate conditions in strict sequence:
   - Condition 1: e OR f → "Free shipping"
   - Condition 2: c AND d → "CNY 20 off"
   - Condition 3: a AND b → "Double points"
3. If all conditions are false, apply "No promotion"

## Retrieved Lessons
- promotion-condition-evaluation-framework: Provides the core structure for evaluating conditions with structured facts
- OD-od08-h12: Demonstrates fact parsing for order_channel, merchandise_subtotal, and product_brands
- OD-od08-h01: Shows how to handle order_day and prior_completed_orders

## Execution Checklist
1. **Check Condition 1 (e OR f):**
   - e: "Includes a store-brand item" → TRUE
   - f: "Order placed on Saturday or Sunday" → FALSE
   - Result: TRUE (e OR f) → Apply "Free shipping"

2. **If Condition 1 is false, check Condition 2 (c AND d):**
   - c: "Order placed through the app" → FALSE (Website)
   - d: "Merchandise subtotal ≥ CNY 200" → FALSE (86 CNY)
   - Result: FALSE → Skip

3. **If Condition 2 is false, check Condition 3 (a AND b):**
   - a: "First order" → TRUE (prior_completed_orders = 0)
   - b: "Membership status is Member" → TRUE
   - Result: TRUE → Apply "Double points" (but Condition 1 already triggered)

4. **Default Fallback:**
   - Only applies if all three conditions are explicitly false

## Cautions
- Must ensure each fact is used exactly once across conditions
- Condition evaluation order is strictly sequential
- Default promotion applies only when all conditions are false
- Conflicting conditions (e.g., e OR f vs a AND b) must be resolved by evaluation order

Current observations and environment feedback always override this skill.