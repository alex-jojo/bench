# Promotion Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by evaluating three conditions in sequence, each using a unique combination of the six facts (a, b, c, d, e, f), and applying the first true condition's label or the default "No promotion".

## Possible Strategies
1. **Identify True Facts**: Check which of the six facts (a-f) are true in the current order.
2. **Evaluate Conditions in Order**: Apply the first true condition's mapped promotion label.
3. **Default to No Promotion**: If all conditions are false, select "No promotion".

## Retrieved Lessons
- **Condition Order Matters**: The evaluation sequence is critical. For example, if the first condition is (a OR b), and b is true, "Double points" applies.
- **Fact Usage**: Each fact (a-f) is used exactly once across the three conditions.
- **Feedback Constraints**: Incorrect feedback only rules out specific labels, leaving ambiguity about condition order.

## Execution Checklist
- **Check True Facts**: 
  - a = False (prior orders = 2)
  - b = True (member)
  - c = False (website)
  - d = False (subtotal = 86)
  - e = False (third-party brands)
  - f = True (Saturday)
- **Evaluate Conditions**:
  1. If (a OR b) is true → "Double points" (e.g., b is true).
  2. If (c OR d) is true → "CNY 20 off" (e.g., d is false, so this condition fails).
  3. If (e OR f) is true → "Free shipping" (e is false, but f is true).
- **Apply First True Condition**: Since f is true, "Free shipping" is selected.

## Cautions
- **Ambiguity in Condition Order**: Feedback only confirms/disconfirms labels, not condition priority. For example, "Free shipping" might apply if (e OR f) is evaluated before other conditions.
- **Default Fallback**: "No promotion" is only used if all conditions are false, which is not the case here.
- **Fact Mutuality**: Ensure facts like a (first order) and prior orders are mutually exclusive.

Current observations and environment feedback always override this skill.