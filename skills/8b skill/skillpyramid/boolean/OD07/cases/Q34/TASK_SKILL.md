# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition in the ordered evaluation sequence (a → b → c → d → e → f).

## Possible Strategies
1. Check if the customer's first order (a) is true
2. Verify membership status (b)
3. Confirm app placement (c)
4. Evaluate subtotal threshold (d)
5. Check store-brand item (e)
6. Verify weekend placement (f)
7. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- When membership (b) is the first true condition, apply "CNY 20 off" promotion
- Subtotal ≥200 (d) only applies if evaluated before other conditions
- Store-brand items (e) and weekend orders (f) have specific promotion rules
- First order (a) triggers a separate promotion rule

## Execution Checklist
1. Check if `prior_completed_orders` equals 0 (condition a)
   - Current value: 2 → false
2. Verify `membership_status` is "Member" (condition b)
   - Current value: "Member" → true
3. Confirm `order_channel` is "App" (condition c)
   - Current value: "Website" → false
4. Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (condition d)
   - Current value: 218 → true (but evaluated after b)
5. Verify `product_brands` includes store-brand (condition e)
   - Current value: "Third-party brands only" → false
6. Check if `order_day` is Saturday/Sunday (condition f)
   - Current value: "Wednesday" → false
7. If all conditions fail, apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- "CNY 20 off" applies to both subtotal ≥200 (d) and membership (b) when they are the first true condition
- Weekend check (f) requires explicit Saturday/Sunday value
- Membership (b) takes precedence over subtotal (d) in evaluation order

Current observations and environment feedback always override this skill.