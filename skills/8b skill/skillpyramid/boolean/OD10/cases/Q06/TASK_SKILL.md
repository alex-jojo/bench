# Promotion Selection via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in sequence and applying the first true condition's promotion. Default to "No promotion" if all conditions fail.

## Possible Strategies
1. Check if the order includes a store-brand item (e) and meets the subtotal threshold (d) → apply "CNY 20 off"
2. Verify if the order was placed on a weekend (f) → apply "Free shipping"
3. Confirm if the customer is a member (b) and ordered via app (c) → apply "Double points"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use "CNY 20 off" when both store-brand item (e) and subtotal ≥ CNY 200 (d) are true
- Prioritize conditions in the order: (d and e) → f → (a and b)
- Default to "No promotion" when none of the conditions are met

## Execution Checklist
- Check if (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 AND product_brands includes store-brand item) → select "CNY 20 off"
- If false, check if order_day is Saturday/Sunday → select "Free shipping"
- If false, check if (membership_status is Member AND order_channel is app) → select "Double points"
- If all false, select "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Ensure all six facts (a-f) are uniquely mapped across conditions
- "Regular customer" status makes membership_status false
- Website orders (non-app) make order_channel false
Current observations and environment feedback always override this skill.