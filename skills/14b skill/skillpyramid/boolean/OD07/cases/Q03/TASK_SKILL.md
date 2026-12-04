# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (from "Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using six unique facts (a-f) exactly once across conditions.

## Possible Strategies
1. Evaluate conditions in the specified order using fact assignments inferred from historical examples.
2. Apply the first true condition or default if all are false.
3. Ensure all six facts are uniquely assigned across conditions.

## Retrieved Lessons
- **promotion-evaluation-logic**: Conditions must be evaluated in sequence, with all six facts used exactly once across the three conditions.
- **OD-od07-h06**: If the first condition is (a AND c AND d), then "CNY 20 off" applies.
- **OD-od07-h18**: If the second condition is (b AND d), then "Free shipping" applies.
- **OD-od07-h03**: If the third condition is (e AND f), then "Free shipping" applies.

## Execution Checklist
1. Check if the first condition (a AND c AND d) is true:
   - a: prior_completed_orders = 0 (true)
   - c: order_channel = "App" (true)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (true)
   - If true, apply **"CNY 20 off"**.

2. If the first condition is false, check the second condition (b AND d):
   - b: membership_status = "Member" (false)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (true)
   - If true, apply **"Free shipping"**.

3. If the second condition is false, check the third condition (e AND f):
   - e: product_brands = "Includes a store-brand item" (true)
   - f: order_day = Saturday/Sunday (false)
   - If true, apply **"Free shipping"**.

4. If all conditions are false, apply the default **"No promotion"**.

## Cautions
- Ensure each fact is used exactly once across conditions.
- Do not assume condition order unless explicitly stated.
- Validate against environment feedback if conditions seem ambiguous.

Current observations and environment feedback always override this skill.