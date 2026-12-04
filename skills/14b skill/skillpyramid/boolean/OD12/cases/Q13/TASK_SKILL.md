# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order by evaluating three ordered conditions using six boolean facts (a-f), prioritizing the first matching condition.

## Possible Strategies
Evaluate conditions in strict sequence using fact combinations from the order details. Apply the first true condition's associated promotion or default to "No promotion" if all conditions fail.

## Retrieved Lessons
- promotion-evaluation-logic: Confirms the need to evaluate conditions in strict order using boolean facts a-f (first order, membership status, app placement, subtotal ≥200, store-brand item, weekend order).
- OD-od12-h04: Demonstrates that "CNY 20 off" applies when a (first order) and d (subtotal ≥200) are true.
- OD-od12-h02: Shows "CNY 20 off" applies when b (member) and c (app) are true.
- OD-od12-h01: Reveals "CNY 20 off" applies when a (first order), d (subtotal ≥200), and ¬e (no store-brand item) are true.

## Execution Checklist
1. Map order details to boolean facts:
   - a: prior_completed_orders = 0? (False: 2 completed orders)
   - b: membership_status = "Member"? (False: "Regular customer")
   - c: order_channel = "App"? (False: "Website")
   - d: merchandise_subtotal ≥ 200? (False: 86 CNY)
   - e: product_brands include store-brand? (False: "Third-party brands only")
   - f: order_day = Saturday/Sunday? (False: Wednesday)

2. Evaluate conditions in order:
   - Condition 1: a AND d? (False)
   - Condition 2: b AND c? (False)
   - Condition 3: a AND d AND ¬e? (False)

3. Apply default "No promotion" since all conditions are false.

## Cautions
- Conditions must be evaluated in strict sequence as defined by the store's logic.
- Each condition uses unique fact combinations (no overlap between conditions).
- Default "No promotion" applies only when all three conditions are false.
- The exact condition definitions are not fully disclosed, but historical data suggests conditions involving (a,d), (b,c), and (a,d,¬e) may exist.

Current observations and environment feedback always override this skill.