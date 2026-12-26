# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using boolean facts about the order to select the correct promotion from four options.

## Possible Strategies
Evaluate conditions in strict sequence using the six boolean facts (a-f). Apply the first true condition's promotion, or default to "No promotion" if all conditions fail.

## Retrieved Lessons
- From **OD-od12-h04**: Condition (a AND d) triggers "CNY 20 off" when first order and subtotal ≥ 200 CNY.
- From **OD-od12-h02**: Condition (b AND c) triggers "CNY 20 off" when customer is a Member and order was placed via App.
- From **OD-od12-h01**: Condition (a AND d AND ¬e) triggers "CNY 20 off" when first order, subtotal ≥ 200 CNY, and no store-brand item.
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict order, with each fact used exactly once across all conditions.

## Execution Checklist
1. Parse order facts into boolean variables:
   - a: prior_completed_orders = 0 → **true**
   - b: membership_status = "Member" → **true**
   - c: order_channel = "Website" → **false**
   - d: merchandise_subtotal ≥ 200 → **false** (86 < 200)
   - e: product_brands includes store-brand → **true**
   - f: order_day = "Saturday" → **true**

2. Evaluate three ordered conditions:
   - **Condition 1**: a AND d → **false** (d is false)
   - **Condition 2**: b AND c → **false** (c is false)
   - **Condition 3**: e OR f → **true** (e is true)

3. Map the first true condition to a promotion:
   - Based on retrieved skills, **Condition 3** (e OR f) likely maps to **"Free shipping"** (since e is explicitly tied to store-brand items in prior examples).

4. If all conditions were false, apply the default **"No promotion"**.

## Cautions
- Conditions must be evaluated in strict sequence; skipping or reordering may lead to incorrect promotions.
- Fact mapping must be exact (each of the six facts a-f is used exactly once across conditions).
- Default "No promotion" applies **only** when all three conditions are false.
- The exact promotion mapping for Condition 3 (e OR f) is inferred from prior examples but not explicitly confirmed in the provided context.

Current observations and environment feedback always override this skill.