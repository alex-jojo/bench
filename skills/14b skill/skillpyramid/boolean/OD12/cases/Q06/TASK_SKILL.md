# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assess promotion eligibility based on structured condition checks using boolean facts from customer orders

## Possible Strategies
Evaluate three ordered conditions sequentially using the six boolean facts (a-f), selecting the first matching promotion from the allowed options, defaulting to "No promotion" if none apply.

## Retrieved Lessons
- promotion-evaluation-logic: Sequential condition evaluation framework for promotions
- OD-od12-h04: Handling numeric thresholds (e.g., CNY 200 subtotal) with a AND d → "CNY 20 off"
- OD-od12-h12: Evaluating store-brand item inclusion and order channel with conditions (a+b), (c+d), (e+f)

## Execution Checklist
1. Parse order facts into boolean variables:
   - a: prior_completed_orders = 0 (true)
   - b: membership_status = "Member" (false, "Regular customer")
   - c: order_channel = "App" (false, "Website")
   - d: merchandise_subtotal ≥ CNY 200 (true, 218)
   - e: product_brands = "Includes a store-brand item" (true)
   - f: order_day = Saturday/Sunday (false, "Wednesday")

2. Evaluate conditions in sequence:
   - Condition 1: a AND b → "Double points" (a=true, b=false → false)
   - Condition 2: c AND d → "CNY 20 off" (c=false, d=true → false)
   - Condition 3: e AND f → "Free shipping" (e=true, f=false → false)

3. Apply default "No promotion" when all conditions fail

## Cautions
- Conditions must be evaluated in strict sequence
- Membership status "Regular customer" explicitly negates condition b
- Order channel "Website" explicitly negates condition c
- Order day must be explicitly Saturday/Sunday for condition f
- Each of the six facts (a-f) occurs exactly once across the three conditions

Current observations and environment feedback always override this skill.