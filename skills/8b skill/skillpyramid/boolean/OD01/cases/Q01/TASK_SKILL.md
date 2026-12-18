# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotion rules based on order facts by reusing shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) checks while incorporating task-specific context.

## Possible Strategies
1. Check if the merchandise subtotal meets the CNY 200 threshold (d)
2. Verify if the order includes a store-brand item (e)
3. Confirm if the order was placed on a weekend (f)
4. Apply the first true condition's corresponding promotion
5. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- Use the shared condition evaluation logic for d, e, and f facts
- Prioritize conditions in the specified order (d → e → f)
- Membership status and order channel affect eligibility for certain promotions
- The first true condition determines the promotion outcome

## Execution Checklist
- Check if merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (fact d)
- Verify if product_brands contains store-brand items (fact e)
- Confirm order_day is Saturday/Sunday (fact f)
- Apply "CNY 20 off" for true d
- Apply "Double points" for true e
- Apply "Free shipping" for true f
- Use "No promotion" if all conditions are false

## Cautions
- Ensure conditions are evaluated in the correct order (d → e → f)
- Membership status (b) and order channel (c) do not override condition order
- The order was placed via website (fact c is false), so app-specific promotions do not apply
- The first true condition takes precedence over subsequent conditions

Current observations and environment feedback always override this skill.