# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion, defaulting to "No promotion" if all conditions fail.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if (b AND d) → "Double points"
2. If false, check if (c AND f) → "CNY 20 off"
3. If false, check if (d AND e) → "Free shipping"
4. If all false, apply "No promotion"

## Retrieved Lessons
- From OD-od05-h17: When (b AND d) is true (member + subtotal ≥200), apply "Double points" even if other conditions like (a AND c) are also true.
- From OD-od05-h08: When (c AND f) is true (App + weekend), apply "CNY 20 off" and override other conditions.
- From OD-od05-h05: When (d AND f) is true (subtotal ≥200 + weekend), apply "Free shipping".
- From promotion-condition-evaluator: Conditions must use each fact exactly once across the three conditions.

## Execution Checklist
1. **Check Condition 1**: Is (b AND d) true? 
   - b = membership_status is "Member" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (218 ≥ 200 → true)
   - If true → Apply "Double points"

2. **If Condition 1 is false**, check Condition 2: Is (c AND f) true?
   - c = order_channel is "App" (true)
   - f = order_day is Saturday/Sunday (Wednesday → false)
   - If true → Apply "CNY 20 off"

3. **If Condition 2 is false**, check Condition 3: Is (d AND e) true?
   - d = true
   - e = product_brands includes store-brand (Third-party brands only → false)
   - If true → Apply "Free shipping"

4. **If all conditions are false**, apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict order. Earlier conditions override later ones.
- Each of the six facts (a-f) must be used exactly once across the three conditions.
- Avoid assuming "CNY 20 off" applies to (a AND b) without explicit validation.
- The default "No promotion" is only used if all conditions fail.

Current observations and environment feedback always override this skill.