# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order characteristics and condition priority.

## Possible Strategies
1. Evaluate the three ordered conditions (a, d, e) in sequence.
2. Use the first true condition to determine the promotion.
3. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- When a (first-time order) is true, the promotion is likely "Double points" (OD-od06-h11).
- Store-brand items (e) often trigger "Free shipping" (OD-od06-h14).
- Subtotal ≥200 (d) and app orders (c) influence promotion selection (OD-od06-h18).

## Execution Checklist
1. **Check if a is true**: 
   - If true, select "Double points" (first-time order).
   - If false, proceed to check d.
2. **Check if d is true**: 
   - If true, select "CNY 20 off" (subtotal ≥200).
   - If false, proceed to check e.
3. **Check if e is true**: 
   - If true, select "Free shipping" (store-brand item).
   - If all false, select "No promotion".

## Cautions
- Condition priority order is critical; incorrect evaluation sequence may lead to wrong promotion selection.
- Feedback rules out "No promotion" in this case, confirming the correct label is among the other options.
- The presence of multiple true conditions (a, d, e) requires strict adherence to the evaluation order.

Current observations and environment feedback always override this skill.