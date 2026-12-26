# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the first applicable promotion from four options ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions, each with unique fact combinations.

## Possible Strategies
Evaluate conditions in strict order using the six facts (a-f). Apply the first true condition. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **evaluate-ordered-promotion-conditions**: Provides abstract framework for ordered condition evaluation. Conditions must be evaluated in sequence, with the first true condition determining the promotion.
- **OD-od01-h13**: Demonstrates that "CNY 20 off" is triggered by `c` (app order) AND `d` (subtotal ≥ CNY 200).
- **OD-od01-h01**: Shows "Free shipping" is triggered by `d` (subtotal ≥ CNY 200) AND `e` (store-brand item).

## Execution Checklist
1. Parse order details into the six facts (a-f):
   - a: First order (prior_completed_orders = 0)
   - b: Membership status = "Member"
   - c: Order channel = "App"
   - d: Merchandise subtotal ≥ CNY 200
   - e: Includes store-brand item
   - f: Order day = Saturday or Sunday

2. Evaluate conditions in sequence:
   - **Condition 1**: Check if `c` AND `d` are true (app order and subtotal ≥ CNY 200). If true, apply **"CNY 20 off"**.
   - **Condition 2**: Check if `e` AND `f` are true (store-brand item and weekend order). If true, apply **"Free shipping"**.
   - **Condition 3**: Check if `a` OR `b` are true (first order or member status). If true, apply **"Double points"**.

3. If all three conditions are false, apply the default **"No promotion"**.

## Cautions
- Ensure each fact is used exactly once across the three conditions.
- Order evaluation must follow strict sequence (Condition 1 → Condition 2 → Condition 3).
- Default promotion is only used when all conditions are explicitly false.
- Avoid assumptions about untested promotion rules.

Current observations and environment feedback always override this skill.