# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order conditions using a structured evaluation of facts and condition priority.

## Possible Strategies
1. Evaluate conditions in order: (a AND c), (b OR d), (e OR f)
2. Use the first true condition to determine the promotion
3. Default to "No promotion" if none of the conditions are met

## Retrieved Lessons
- Conditions must be evaluated in strict order: (a AND c) → (b OR d) → (e OR f)
- "Free shipping" applies if (e OR f) is true
- "CNY 20 off" applies if (b OR d) is true
- "Double points" applies if (a AND c) is true
- Default to "No promotion" if all conditions are false

## Execution Checklist
1. Check if (a AND c) is true (first order via app)
   - If true, apply "Double points"
2. If not, check if (b OR d) is true (member or subtotal ≥200)
   - If true, apply "CNY 20 off"
3. If not, check if (e OR f) is true (store-brand item or weekend order)
   - If true, apply "Free shipping"
4. If none are true, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones
- Ensure facts are correctly interpreted: a = first order, b = member, c = app, d = subtotal ≥200, e = store-brand, f = weekend
- Verify that the correct promotion is selected based on the first true condition
- "Free shipping" is only applicable if (e OR f) is true and other conditions are false

Current observations and environment feedback always override this skill.