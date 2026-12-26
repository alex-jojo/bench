# Promotion Evaluation for Store Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for customer orders using a standardized condition hierarchy, mapping to one of four allowed promotion labels.

## Possible Strategies
Use the shared promotion evaluation logic with priority order: 
1. First-order member status (a AND b) → "Double points"
2. Store-brand subtotal ≥ CNY200 (d AND e) → "Free shipping"
3. Weekend app order (f AND c) → "CNY 20 off"
4. Default to "No promotion" if none apply

## Retrieved Lessons
- **OD-od09-h05**: First-time member status (a AND b) maps to "Double points" as top priority
- **od-od09-h02**: App-order with ≥CNY200 subtotal (a, c, d) can trigger "CNY 20 off" if lower-priority conditions fail
- **od-od09-h12**: No promotion applies when membership is true but d AND e are false

## Execution Checklist
1. Parse order data into the six structured facts:
   - a: prior_completed_orders = 0 (true)
   - b: membership_status = "Member" (true)
   - c: order_channel = "App" (true)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (true)
   - e: product_brands = "Includes a store-brand item" (true)
   - f: order_day = Saturday/Sunday (false)

2. Evaluate conditions in priority sequence:
   - **Condition 1**: a AND b → true (first-order member)
     - Apply "Double points" promotion
   - **Condition 2**: d AND e → true (store-brand subtotal ≥ 200)
     - Skipped since Condition 1 was true
   - **Condition 3**: f AND c → false (not weekend)
     - Skipped since Condition 1 was true

3. Map result to promotion label:
   - "Double points" (from Condition 1)

## Cautions
- Condition order is critical - must follow a AND b > d AND e > f AND c priority
- Must ensure each of the six facts is used exactly once across conditions
- Default promotion is only applied when all three conditions are false

Current observations and environment feedback always override this skill.