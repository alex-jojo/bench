# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Promotion Selection: Evaluate order facts against prioritized conditions to determine the applicable promotion.

## Possible Strategies
1. Check if the customer has no prior orders (fact a)
2. Verify membership status (fact b)
3. Check for store-brand items (fact e)
4. Evaluate weekend orders (fact f)
5. Check subtotal threshold (fact d)
6. Confirm order channel (fact c)
7. Apply default "No promotion" if all conditions fail

## Retrieved Lessons
- Conditions must be evaluated in strict priority order: a → b → c → d → e → f
- "Double points" applies only when a is true and no higher-priority conditions are met
- "CNY 20 off" requires membership (b) when no higher-priority conditions override
- "Free shipping" applies when store-brand (e) and weekend (f) conditions are met
- Default "No promotion" applies only when all conditions are false

## Execution Checklist
1. Check if prior_completed_orders = 0 (fact a) - Current value: 2 → false
2. Verify membership_status = "Member" (fact b) - Current value: "Regular customer" → false
3. Confirm order_channel = "App" (fact c) - Current value: "Website" → false
4. Check merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (fact d) - Current value: 86 → false
5. Verify product_brands includes store-brand (fact e) - Current value: "Third-party brands only" → false
6. Confirm order_day is Saturday/Sunday (fact f) - Current value: "Wednesday" → false
7. Apply default "No promotion" since all conditions are false

## Cautions
- Conditions must be evaluated in exact order: a → b → c → d → e → f
- "No promotion" is the only valid output when all conditions fail
- Ensure facts are interpreted strictly as defined in the task structure
- Do not apply promotions from other skills when conditions are not met

Current observations and environment feedback always override this skill.