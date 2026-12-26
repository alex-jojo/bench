# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using the six predefined facts (a-f)

## Possible Strategies
Evaluate conditions in strict sequence using the following structure:
1. First condition: a (first order) AND b (member status)
2. Second condition: c (app channel) AND d (subtotal ≥ CNY 200)
3. Third condition: e (store-brand item) AND f (weekend order)
Apply the first matching promotion label and stop evaluation. If all conditions fail, apply the default "No promotion"

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition evaluation framework where conditions must be checked in strict order, with default only used when all conditions fail
- **OD-od12-h09**: Fact mapping for membership, order day, and product brands (b AND f → "Double points")
- **OD-od12-h04**: Subtotal and prior order handling (a AND d → "CNY 20 off")
- **OD-od12-h12**: Condition order structure (a AND b → "Double points", c AND d → "CNY 20 off", e AND f → "Free shipping")

## Execution Checklist
1. Parse order metadata into the six predefined facts:
   - a: prior_completed_orders = 0
   - b: membership_status = "Member"
   - c: order_channel = "App"
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200
   - e: product_brands = "Includes a store-brand item"
   - f: order_day = "Saturday" or "Sunday"
2. Evaluate conditions in strict order:
   - Condition 1: a AND b → "Double points"
   - Condition 2: c AND d → "CNY 20 off"
   - Condition 3: e AND f → "Free shipping"
3. Apply the first matching promotion label
4. If all conditions are false, apply "No promotion" as the default

## Cautions
- Conditions must be evaluated in strict sequence - higher priority conditions must be checked first
- Default "No promotion" is only used when all three conditions explicitly fail
- Each condition must use a unique combination of facts (a-f) without overlap
- Environment feedback may override this skill if new conditions are revealed

Current observations and environment feedback always override this skill.