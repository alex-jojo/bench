# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition in an ordered evaluation sequence.

## Possible Strategies
1. Check if the customer is a member (b) and the subtotal is ≥200 (d). If true, map to "Double points" or "Free shipping" based on condition priority.
2. If the first condition is false, check if the order includes a store-brand item (e) or was placed on Saturday (f). If true, map to "Free shipping".
3. If all conditions are false, use the default "No promotion" (though feedback rules this out in this case).

## Retrieved Lessons
- **OD-od06-h02**: Member (b) and subtotal ≥200 (d) combination triggers "Double points" or "Free shipping" depending on condition priority.
- **OD-od06-h14**: Store-brand item (e) typically maps to "Free shipping".
- **OD-od06-h18**: When a, b, c, d are true and e/f are false, prioritize conditions that combine a/b or c/d. "Double points" is more likely if a/b are prioritized.
- **OD-od06-h15**: Conditions e (store-brand) or f (Saturday) may override d (subtotal ≥200) if evaluated first.

## Execution Checklist
1. **Verify Facts**: 
   - b = true (member)
   - d = true (subtotal ≥200)
   - e = true (store-brand item)
   - f = true (Saturday)
2. **Evaluate Conditions in Order**:
   - If (b AND d) is true → "Double points"
   - Else if (e OR f) is true → "Free shipping"
   - Else if (c AND a) is true → "CNY 20 off"
   - Else → "No promotion" (invalidated by feedback)
3. **Map to Promotion**: 
   - First true condition determines the label. Since (b AND d) is true, prioritize "Double points" unless feedback suggests otherwise.

## Cautions
- Feedback only eliminates submitted labels, not confirms others. "No promotion" is ruled out but does not confirm the exact condition order.
- Store-brand (e) and Saturday (f) conditions may have conflicting priority rules. Ensure the first true condition is evaluated correctly.
- If conditions are misordered, the promotion may differ from expected. Prioritize (b AND d) over (e OR f) unless feedback indicates otherwise.

Current observations and environment feedback always override this skill.