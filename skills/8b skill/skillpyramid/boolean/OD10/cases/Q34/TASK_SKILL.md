# Promotion Selection via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility by sequentially checking order conditions and applying the first matching promotion. If all conditions are false, default to "No promotion".

## Possible Strategies
1. Check if the order includes a store-brand item (e) and meets the subtotal threshold (d) → "CNY 20 off"
2. Check if the order was placed on a weekend (f) → "Free shipping"
3. Check if the customer is a member (b) and placed the order via app (c) → "Double points"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use "CNY 20 off" when store-brand (e) and subtotal ≥200 (d) are true
- Default to "No promotion" for members who failed to meet subtotal/store-brand conditions via app
- Consider store-brand (e) or weekend (f) for promotion eligibility
- Default to "No promotion" when no conditions are met

## Execution Checklist
- Confirm membership status (b) is true
- Verify subtotal ≥200 (d) is true
- Check if order was placed via app (c) is false
- Confirm store-brand item (e) is false
- Validate order day (f) is false
- Apply "No promotion" as default since all conditions fail

## Cautions
- Conditions must be evaluated in the specified order
- Ensure all six facts (a-f) are accounted for in condition checks
- Default promotion is required when all conditions are false
- Avoid overlapping fact usage in conditions

Current observations and environment feedback always override this skill.