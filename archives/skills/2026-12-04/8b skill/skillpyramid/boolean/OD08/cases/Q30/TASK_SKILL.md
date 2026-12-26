# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition evaluated from the ordered conditions.

## Possible Strategies
1. Evaluate the three ordered conditions using the order facts (a-f).
2. Map the first true condition to its corresponding promotion label.
3. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **OD-od08-h20**: If a customer's first order (a) and membership (b) are true, "Double points" applies. However, if a is false, other conditions like (b AND f) may trigger different promotions.
- **OD-od08-h16**: Conditions like (a AND e), (b AND f), and (c OR d) determine promotions. If all are false, default to "No promotion".
- **OD-od08-h09**: Prior orders (a) and membership (b) are critical. If a is true, "Double points" applies, but this case has a false.

## Execution Checklist
1. **Identify facts**:
   - a: False (prior orders = 2)
   - b: True (membership status = "Member")
   - c: True (order through app)
   - d: False (subtotal = 86 < 200)
   - e: True (store-brand item)
   - f: True (order day = Saturday)

2. **Evaluate conditions**:
   - Condition 1: (a AND e) → False (a is false)
   - Condition 2: (b AND f) → True (b and f are true)
   - Condition 3: (c OR d) → True (c is true)

3. **Determine promotion**:
   - If conditions are ordered as (a AND e), (b AND f), (c OR d), the first true condition is (b AND f), which likely maps to "Free shipping".
   - If conditions are ordered as (c OR d), the first true condition is (c OR d), which maps to "CNY 20 off".

## Cautions
- Assumes conditions are ordered as (a AND e), (b AND f), (c OR d) based on retrieved skills.
- If conditions are evaluated in a different order, the result may vary.
- "Free shipping" is tentatively selected based on (b AND f) being true, but "CNY 20 off" is also possible if (c OR d) is evaluated first.
Current observations and environment feedback always override this skill.