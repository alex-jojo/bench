# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label by evaluating three ordered conditions and a default option.

## Possible Strategies
Evaluate the three conditions in sequence. The first true condition determines the promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od05-h15**: The first true condition (e.g., a = no prior orders) triggers "Double points".
- **OD-od05-h02**: "Double points" applies if a is true and no other conditions are met.
- **OD-od05-h14**: Store-brand items (e) or Saturday (f) can override other conditions, but "Double points" is invalid here.

## Execution Checklist
1. **Check a (prior orders = 0)**: True in this case.
2. **Check c (app)**: True in this case.
3. **Check d (subtotal ≥200)**: True in this case.
4. **Map first true condition to promotion**:
   - If **a** is first true → "Double points".
   - If **c** is first true → "Double points".
   - If **d** is first true → "CNY 20 off" or "Free shipping".
5. **Use default "No promotion"** if all conditions are false.

## Cautions
- Ambiguity in condition ordering may affect results. Prioritize **a** (no prior orders) over **d** (subtotal) or **c** (app) if they are part of the three conditions.
- Feedback rules out "CNY 20 off", so focus on "Double points" or "Free shipping" based on condition priority.

Current observations and environment feedback always override this skill.