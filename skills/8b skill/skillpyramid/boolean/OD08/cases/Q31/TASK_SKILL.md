# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order conditions and feedback, using a structured evaluation of facts and condition order.

## Possible Strategies
1. **Identify True Facts**: Check which of the six facts (a-f) are true in the order.
2. **Evaluate Conditions**: Apply the three ordered conditions to determine the first true condition.
3. **Map to Promotion**: Assign the promotion linked to the first true condition.
4. **Use Default**: If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od08-h17**: Feedback rules out "Double points" as incorrect.
- **OD-od08-h02**: Conditions c (app) and d (subtotal ≥200) are relevant, but d is false here.
- **OD-od08-h04**: Store-brand item (e) is a critical condition, but "No promotion" was incorrect.
- **OD-od08-h07**: Saturday (f) and subtotal (d) are key factors, but d is false here.
- **OD-od08-h11**: All facts being true leads to "Double points", but that was ruled out.
- **OD-od08-h18**: Membership (b) and Saturday (f) determine outcomes, confirming "CNY 20 off" as valid.

## Execution Checklist
1. **Check True Facts**: 
   - a = True (first order)
   - b = True (member)
   - c = True (app)
   - d = False (subtotal < 200)
   - e = True (store-brand item)
   - f = True (Saturday)
2. **Evaluate Conditions in Order**:
   - If condition 1 (e.g., `b and f`) is true → "CNY 20 off"
   - If condition 2 (e.g., `e`) is true → "Free shipping"
   - If condition 3 (e.g., `f`) is true → "Free shipping"
3. **Map to Promotion**:
   - "CNY 20 off" if `b and f` is first true condition.
   - "Free shipping" if `e` or `f` is first true condition.
4. **Use Default**:
   - Only if all conditions are false (not applicable here).

## Cautions
- Feedback only rules out submitted labels, so multiple possibilities remain.
- The correct label depends on condition order and fact mapping that isn't explicitly provided.
- Prioritize conditions involving membership (b) and Saturday (f) when evaluating promotions.
- If "CNY 20 off" is ruled out, consider "Free shipping" based on store-brand items (e) or Saturday (f).

Current observations and environment feedback always override this skill.