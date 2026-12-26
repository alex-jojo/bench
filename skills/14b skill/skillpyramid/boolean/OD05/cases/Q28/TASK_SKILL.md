# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## Possible Strategies
Evaluate conditions in sequence using the six distinct facts (a-f). Use the first true condition to determine the promotion. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- **OD-od05-h08**: When order is placed via **App** (c) **and** on a **weekend** (f), the promotion is **"CNY 20 off"**. This condition takes precedence over others.
- **OD-od05-h17**: When **membership is "Member"** (b) **and** **subtotal ≥ CNY 200** (d), the promotion is **"Double points"**. This applies when Condition 1 is false.
- **OD-od05-h05**: When **subtotal ≥ CNY 200** (d) **and** **order is on a weekend** (f), the promotion is **"Free shipping"**. This applies when Conditions 1 and 2 are false.

## Execution Checklist
1. **Check Condition 1**: `order_channel = "App"` **AND** `order_day = "Saturday" or "Sunday"` (c AND f). If true, apply **"CNY 20 off"**.
2. **Check Condition 2**: `prior_completed_orders = 0` **AND** `membership_status = "Member"` (a AND b). If true, apply **"Double points"**.
3. **Check Condition 3**: `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200` **OR** `product_brands = "Includes a store-brand item"` (d OR e). If true, apply **"Free shipping"**.
4. **Default**: If all conditions are false, apply **"No promotion"**.

## Cautions
- Conditions must be evaluated in **strict order**. Earlier conditions override later ones.
- Each fact (a-f) must be used **exactly once** across the three conditions.
- Do not assume promotions based on **partial** fact matches. Use the full condition logic.
- The **membership_status** must be "Member" (not "Regular customer") for Condition 2 to apply.

Current observations and environment feedback always override this skill.