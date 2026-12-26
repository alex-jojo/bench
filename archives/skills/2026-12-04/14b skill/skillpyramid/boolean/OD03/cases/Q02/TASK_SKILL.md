# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion conditions for an order using six binary facts (a-f) in priority order, selecting the first matching promotion or defaulting to "No promotion".

## Possible Strategies
1. Parse the order details into the six binary facts (a-f)
2. Evaluate conditions in priority order using the facts
3. Select the first matching promotion label or default

## Retrieved Lessons
- From **promotion-application-logic**: Conditions must be evaluated in strict priority order using unique combinations of the six facts (a-f). The default "No promotion" is only used when all conditions fail.
- From **OD-od03-h07**: When a (first order) and c (app) are true but e (store-brand item) is false, "Double points" may be incorrectly assumed but should be ruled out.
- From **OD-od03-h18**: Membership status as "Regular customer" (b=false) may block promotions regardless of other conditions in some cases.

## Execution Checklist
1. **Parse order facts**:
   - a = prior_completed_orders == 0? (false)
   - b = membership_status == "Member"? (false)
   - c = order_channel == "App"? (true)
   - d = merchandise_subtotal >= 200? (false)
   - e = product_brands includes store-brand? (true)
   - f = order_day is Saturday/Sunday? (false)

2. **Evaluate conditions in priority order**:
   - **Condition 1**: Likely involves c (app) and d (subtotal >=200) → false (d is false)
   - **Condition 2**: Likely involves e (store-brand) and f (weekend) → false (f is false)
   - **Condition 3**: Likely involves a (first order) and b (membership) → false (both are false)

3. **Apply default**:
   - If all conditions fail, select "No promotion" as the default.

## Cautions
- Ensure conditions are evaluated in the exact priority order specified by the task.
- Verify that each condition uses unique combinations of the six facts (a-f).
- Membership status (b) may override other conditions in some cases, but this is not explicitly defined in the task.
- The exact mapping of conditions to promotion labels is not fully specified, so rely on the default when conditions are ambiguous.

Current observations and environment feedback always override this skill.