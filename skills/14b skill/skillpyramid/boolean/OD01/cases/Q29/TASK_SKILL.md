# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts (a-f) to determine the first applicable promotion from four options.

## Possible Strategies
1. Parse order data into six binary facts (a-f)
2. Define three conditions using unique fact combinations
3. Evaluate conditions in order, selecting the first true one
4. Apply default if all conditions are false

## Retrieved Lessons
- From **evaluate-ordered-promotion-conditions**: Conditions must be evaluated in strict order, with each fact used exactly once across conditions.
- From **OD-od01-h06**: If all facts are false, default to "No promotion".
- From **OD-od01-h09**: When a, b, e, f are true, prioritize checking a AND b for "Double points" or e AND f for "Free shipping".

## Execution Checklist
1. **Parse Facts**:
   - a = prior_completed_orders == 0 → **True**
   - b = membership_status == "Member" → **False** (Regular customer)
   - c = order_channel == "App" → **False** (Website)
   - d = merchandise_subtotal >= 200 → **True** (218)
   - e = includes store-brand item → **True**
   - f = order_day is Saturday/Sunday → **True**

2. **Evaluate Conditions**:
   - **Condition 1**: a AND b → False (b is false)
   - **Condition 2**: c AND d → False (c is false)
   - **Condition 3**: e AND f → **True**

3. **Apply Promotion**:
   - Since Condition 3 (e AND f) is true, apply **"Free shipping"**

4. **Default**:
   - Only apply "No promotion" if all three conditions are false.

## Cautions
- Ensure each fact is used exactly once across conditions.
- Conditions must be evaluated in the specified order.
- Default promotion is only applied when all three conditions are explicitly false.
- Avoid assumptions about untested promotion rules.

Current observations and environment feedback always override this skill.