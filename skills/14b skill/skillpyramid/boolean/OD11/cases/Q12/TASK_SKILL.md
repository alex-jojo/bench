# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on six boolean facts (a-f) and predefined condition order, selecting the first applicable promotion from four options.

## Possible Strategies
1. Parse order facts into boolean variables a-f
2. Evaluate conditions in fixed sequence using fact combinations
3. Map first true condition to promotion label
4. Apply default "No promotion" if all conditions fail

## Retrieved Lessons
- Free shipping applies when (c AND d) is true (app order with ≥CNY200 subtotal)
- "CNY 20 off" applies when store-brand item condition (e) is first true in evaluation
- Evaluation order determines which condition takes precedence even if multiple are true

## Execution Checklist
1. Confirm fact mapping:
   - a = prior_completed_orders == 0 (false)
   - b = membership_status == "Member" (false)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands contains store-brand (false)
   - f = order_day is weekend (true)

2. Evaluate conditions in sequence:
   - Condition 1: e (store-brand item) → false
   - Condition 2: c AND d (app + ≥CNY200) → false
   - Condition 3: e AND f (store-brand + weekend) → false

3. Apply default promotion "No promotion" when all conditions are false

## Cautions
- Ensure fact mapping matches exact definitions (e.g., "Regular customer" explicitly negates b)
- Verify condition evaluation order (e → c AND d → e AND f)
- Confirm "No promotion" is the default when all conditions fail

Current observations and environment feedback always override this skill.