# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on order attributes by evaluating three ordered conditions and a default.

## Possible Strategies
1. Check if the customer's first order (a) is true
2. Evaluate membership status (b) and order day (f) for conditions
3. Verify subtotal (d) and store-brand item (e) for conditions

## Retrieved Lessons
- If a customer's first order (a) and membership status (b) are both true, "Double points" applies.
- Store-brand items (e) and weekend orders (f) affect promotion selection but are secondary to first-order conditions.
- The promotion is determined by the first true condition in the ordered list. If all conditions fail, default to "No promotion".

## Execution Checklist
- Check if the customer has no prior orders (a = true)
- Verify membership status (b = "Member")
- Confirm order channel (c = "Website" → false)
- Check subtotal ≥ CNY 200 (d = true)
- Confirm store-brand item (e = true)
- Verify order day (f = "Saturday" → true)

Evaluate conditions in this order:
1. If (a AND b) → "Double points"
2. If (e OR f) → "Free shipping"
3. If (d) → "CNY 20 off"
4. Default to "No promotion" if all conditions fail

## Cautions
- Conditions are evaluated in strict order; ensure correct mapping of facts to conditions.
- Default applies only if all conditions are false.
- Feedback ruling out "Double points" indicates the first condition (a AND b) may not apply.

Current observations and environment feedback always override this skill.