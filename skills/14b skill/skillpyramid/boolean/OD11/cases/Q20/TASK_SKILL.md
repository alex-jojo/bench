# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using available facts to determine the first applicable promotion label, or apply the default if none apply.

## Possible Strategies
1. Check condition 1: App order with subtotal ≥ CNY 200 (c AND d)
2. Check condition 2: Store-brand item and weekend order (e AND f)
3. Check condition 3: First order or member status (a OR b)
4. Apply default "No promotion" if all conditions fail

## Retrieved Lessons
- Free shipping applies for app orders with ≥CNY200 subtotal (OD-od11-h09)
- Evaluation order is critical for determining which condition takes precedence (promotion-condition-evaluation)
- Subtotal <200 and non-app orders require different evaluation (OD-od11-h13)

## Execution Checklist
1. Verify fact values:
   - c (app order): TRUE
   - d (subtotal ≥200): FALSE (86 < 200)
   - e (store-brand item): FALSE (third-party brands)
   - f (weekend order): FALSE (Wednesday)
   - a (first order): FALSE (2 prior orders)
   - b (member status): FALSE (Regular customer)

2. Evaluate conditions in order:
   - Condition 1 (c AND d): FALSE
   - Condition 2 (e AND f): FALSE
   - Condition 3 (a OR b): FALSE

3. Apply default promotion label: "No promotion"

## Cautions
- Strictly follow the predefined condition evaluation order
- Ensure accurate fact mapping to conditions
- Default to "No promotion" when all conditions fail
- Membership status "Regular customer" explicitly negates fact b

Current observations and environment feedback always override this skill.