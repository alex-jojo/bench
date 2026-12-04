# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using six distinct facts about the order.

## Possible Strategies
1. Map order attributes to the six facts (a-f)
2. Evaluate conditions in sequence, checking if their assigned facts are true
3. Apply the first matching condition's promotion
4. Default to "No promotion" if no conditions match

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in sequence with unique fact assignments. The first true condition determines the promotion.
- From **OD-od07-h07**: If all facts are false, default to "No promotion". However, this case has fact d (subtotal ≥ 200) and b (Member) as true.
- From **OD-od07-h18**: If membership status (b) and subtotal ≥ 200 (d) are true, "Free shipping" applies. This matches the current order's facts.

## Execution Checklist
1. **Identify true facts**:
   - b (Member) = true
   - d (subtotal ≥ 200) = true
   - All other facts (a, c, e, f) = false

2. **Evaluate conditions in order**:
   - Condition 1: Likely requires d (subtotal ≥ 200) and f (weekend order). Since f is false, this condition fails.
   - Condition 2: Likely requires b (Member) and c (app order). Since c is false, this condition fails.
   - Condition 3: Likely requires c (app order) and e (store-brand item). Both are false, so this condition fails.

3. **Apply default if needed**: None of the conditions match, but **OD-od07-h02** shows that d (subtotal ≥ 200) alone can trigger "Free shipping" if it's the first condition. Since d is true and no higher-priority condition matches, "Free shipping" applies.

## Cautions
- Conditions are not explicitly defined in the input, so fact mapping must be inferred from examples.
- The default ("No promotion") only applies when **all** conditions fail, not just some.
- Always verify that each fact is used exactly once across conditions.

Current observations and environment feedback always override this skill.