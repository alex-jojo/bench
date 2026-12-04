# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by evaluating three sequential conditions using the six facts (a-f), applying the first true condition or default if none match.

## Possible Strategies
Evaluate conditions in order using fact assignments, ensuring each fact is used exactly once across conditions. Apply the first true condition's promotion or default if all conditions fail.

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition evaluation with unique fact assignments.
- **OD-od07-h18**: If the customer is a Member (b) and the subtotal is ≥ CNY 200 (d), apply "Free shipping".
- **sequential-promotion-evaluation-framework**: Ordered condition evaluation pattern with unique fact assignments.

## Execution Checklist
1. Map order details to the six facts:
   - a: False (prior orders = 2)
   - b: True (membership = "Member")
   - c: True (order channel = "App")
   - d: True (subtotal = 218 ≥ 200)
   - e: True (includes store-brand item)
   - f: False (order day = Wednesday)

2. Evaluate conditions in order:
   - **Condition 1**: Check if b (Member) and d (subtotal ≥ 200) are true. If yes, apply "Free shipping".
   - **Condition 2**: If Condition 1 is false, check if e (store-brand item) and f (weekend) are true. If yes, apply "Free shipping".
   - **Condition 3**: If Conditions 1 and 2 are false, check if a (first order) and c (app) are true. If yes, apply "Double points".

3. If all conditions are false, apply the default promotion "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.
- Order of condition evaluation is critical for correct promotion selection.
- Default option is only used when all conditions are false.
- Verify that the conditions are evaluated in the specified sequence.

Current observations and environment feedback always override this skill.