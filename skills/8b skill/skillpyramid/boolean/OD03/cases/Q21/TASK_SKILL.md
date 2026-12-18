# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on evaluated conditions in a specific order, using the six facts (a-f) to select between "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. **Identify Applicable Facts**: Check which of the six facts (a-f) apply to the current order.
2. **Evaluate Conditions in Order**: Use the three conditions structured as:
   - Condition 1: (a OR b) → "Double points"
   - Condition 2: (c OR d) → "CNY 20 off"
   - Condition 3: (e OR f) → "Free shipping"
3. **Apply Default**: If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od03-h04**: Rules out "Double points" when a, c, d, e, and f are true.
- **Promotion-ConditionEvaluator**: Conditions are evaluated in sequence, with the first true condition determining the promotion.
- **OD-od03-h18**: Defaults to "No promotion" if none of the conditions are met.

## Execution Checklist
1. **Check Facts**:
   - a = False (prior orders = 2)
   - b = False (membership = "Regular customer")
   - c = True (order channel = "App")
   - d = True (subtotal = 218 CNY)
   - e = False (product brands = "Third-party brands only")
   - f = True (order day = "Saturday")
2. **Evaluate Conditions**:
   - Condition 1: (a OR b) → False
   - Condition 2: (c OR d) → True (both c and d are true)
   - Condition 3: (e OR f) → True (f is true)
3. **Select Promotion**:
   - Since Condition 2 is true, apply "CNY 20 off".
   - However, feedback indicates "CNY 20 off" was incorrect. Re-evaluate conditions for potential misalignment.

## Cautions
- **Condition Order**: Ensure conditions are evaluated in the specified sequence.
- **Feedback Override**: Current observations and environment feedback always override this skill.
- **Ambiguity**: If conditions are unclear, prioritize the first true condition or default to "No promotion".