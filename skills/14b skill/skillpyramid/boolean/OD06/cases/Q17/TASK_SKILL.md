# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions composed of factual predicates.

## Possible Strategies
Evaluate three ordered conditions in sequence, applying the first true condition. If all conditions are false, use the default "No promotion". Conditions are composed of the six facts (a-f) without overlap.

## Retrieved Lessons
- From **OD-od06-h15**: If the first condition checks `f` (weekend order), "Free shipping" applies immediately, overriding other promotions.
- From **OD-od06-h16**: The combination of `b` (member) and `e` (store-brand item) maps to "CNY 20 off" when no earlier condition is true.
- From **OD-od06-h13**: The combination of `d` (subtotal ≥ CNY 200) and `e` (store-brand item) triggers "CNY 20 off" if `f` is false.
- From **promotion-condition-evaluation**: The order of conditions is critical; earlier conditions override later ones.

## Execution Checklist
1. Parse the order metadata into factual booleans:
   - `a` = false (prior orders = 2)
   - `b` = true (membership = "Member")
   - `c` = true (order_channel = "App")
   - `d` = true (subtotal = CNY 218 ≥ 200)
   - `e` = true (product_brands = "Includes a store-brand item")
   - `f` = true (order_day = "Saturday")
   
2. Construct three ordered conditions using the six facts without overlap. Based on retrieved patterns:
   - **Condition 1**: `f` (weekend order) → "Free shipping"
   - **Condition 2**: `d AND e` (subtotal ≥ 200 + store-brand item) → "CNY 20 off"
   - **Condition 3**: `b AND c` (member + app channel) → "Double points"
   
3. Evaluate conditions in sequence:
   - **Condition 1**: `f` is true → Apply "Free shipping" immediately.
   - If `f` were false, check `d AND e` (true) → Apply "CNY 20 off".
   - If both `f` and `d AND e` were false, check `b AND c` (true) → Apply "Double points".
   - If all conditions are false, apply "No promotion".

4. Map the first true condition to its associated promotion label.

## Cautions
- The order of conditions is **critical**; earlier conditions override later ones.
- The exact mapping of facts to conditions is inferred from historical patterns but may vary.
- Do not assume the order of conditions if not explicitly stated in the current task context.
- "No promotion" is only used if **all three conditions are explicitly false**.

Current observations and environment feedback always override this skill.