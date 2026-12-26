# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order facts against a hierarchy of three conditions to determine the applicable promotion, defaulting to "No promotion" if no conditions are met.

## Possible Strategies
1. Parse order data into the six structured facts (a-f)
2. Evaluate conditions in predefined order using logical combinations of facts
3. Apply the first matching condition's promotion
4. Use "No promotion" if no conditions are satisfied

## Retrieved Lessons
- From **ordered-condition-evaluation-for-promotion-assignment**: The core logic requires sequential evaluation of three conditions, with the first true condition determining the promotion.
- From **OD-od04-h18**: When all facts are false (as in this case), the default "No promotion" applies.
- From **OD-od04-h05**: Conditions requiring membership (b) or first-order status (a) will not apply when those facts are false.

## Execution Checklist
1. **Check fact a**: Is this the customer's first order? (prior_completed_orders = 0) → False (2 prior orders)
2. **Check fact b**: Is membership status "Member"? → False ("Regular customer")
3. **Check fact c**: Was order placed through the app? → False ("Website")
4. **Check fact d**: Is subtotal ≥ CNY 200? → False (86 CNY)
5. **Check fact e**: Does order include store-brand item? → False ("Third-party brands only")
6. **Check fact f**: Was order placed on weekend? → False ("Wednesday")
7. **Evaluate conditions**: None of the three ordered conditions are satisfied (all facts are false)
8. **Apply default**: Use "No promotion" as no conditions are met

## Cautions
- The exact structure of the three conditions is not fully determined by this case
- The default "No promotion" must be explicitly used when all conditions fail
- All six facts must be uniquely assigned across the three conditions (no overlaps)

Current observations and environment feedback always override this skill.