# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotion rules based on order facts by reusing shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) checks while incorporating task-specific context.

## Possible Strategies
1. Check if the merchandise subtotal is ≥ CNY 200 (d)
2. If not, check if the order includes a store-brand item (e)
3. If not, check if the order was placed on a weekend (f)
4. If all conditions are false, apply default "No promotion"

## Retrieved Lessons
- Use shared condition evaluation logic for d, e, and f facts
- Prioritize conditions in the order: d → e → f
- Apply "Double points" when store-brand (e) is true
- "CNY 20 off" applies to subtotal ≥200 (d)
- "Free shipping" applies to weekend orders (f)
- Default to "No promotion" if none apply

## Execution Checklist
- Check if merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d)
- If false, check if product_brands includes store-brand item (e)
- If false, check if order_day is Saturday/Sunday (f)
- If all false, select "No promotion" as default

## Cautions
- Conditions must be evaluated in the exact order: d → e → f
- Ensure correct mapping of facts to conditions
- Do not override promotion mapping rules from shared evaluation
- Verify that membership status (b) and first-order status (a) do not create conflicting rules

Current observations and environment feedback always override this skill.