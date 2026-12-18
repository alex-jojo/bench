# Promotion Selector by Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion based on ordered condition evaluation of order attributes.

## Possible Strategies
1. Check if the order includes a store-brand item (e) and meets the subtotal threshold (d) → apply "CNY 20 off"
2. If not, check if the order was placed on a weekend (f) → apply "Free shipping"
3. If not, check if the customer is a member (b) and ordered via app (c) → apply "Double points"
4. Default to "No promotion" if none of the conditions are met

## Retrieved Lessons
- Use (d and e) as the first condition for "CNY 20 off" when both are true
- Prioritize store-brand and subtotal conditions before checking membership/app status
- Ensure conditions are evaluated in the exact order specified

## Execution Checklist
- Confirm the order includes a store-brand item (e) and subtotal ≥ CNY 200 (d)
- If both are true, select "CNY 20 off"
- If not, check if order day is Saturday/Sunday (f) for "Free shipping"
- If not, verify membership status (b) and app usage (c) for "Double points"
- If all conditions fail, default to "No promotion"

## Cautions
- Conditions must be evaluated in the exact order specified
- Ensure all six facts (a-f) are used once across conditions
- Do not apply overlapping conditions
- Default promotion is only used when all conditions fail

Current observations and environment feedback always override this skill.