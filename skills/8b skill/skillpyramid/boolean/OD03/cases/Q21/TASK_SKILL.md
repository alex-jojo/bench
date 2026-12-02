# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition among three ordered conditions or the default.

## Possible Strategies
Evaluate the three ordered conditions in sequence. The first true condition determines the promotion. If all conditions are false, use the default. Prioritize conditions that combine multiple facts (e.g., subtotal ≥ CNY 200 and store-brand item) over single-fact triggers.

## Retrieved Lessons
- **Condition d (subtotal ≥ CNY 200)** is a strong trigger for "CNY 20 off" when it is the first true condition.
- **Condition c (placed via app)** and **condition f (Saturday)** may also influence the outcome but are secondary to d.
- **Condition e (store-brand item)** is false in this case, so it does not override d.

## Execution Checklist
1. **Check condition d**: The subtotal is CNY 218 (≥ 200) → **True**.
2. **Check condition e**: The order includes third-party brands only → **False**.
3. **Check condition f**: The order was placed on Saturday → **True**.
4. **Map the first true condition (d)** to "CNY 20 off" based on historical patterns.
5. **Confirm "No promotion" is invalid** as feedback rules it out.

## Cautions
- Conflicting patterns in retrieved skills; actual mapping depends on problem-specific rules.
- Prioritize the first true condition regardless of other facts.
- Ensure the conditions are evaluated in the correct order as specified.

Current observations and environment feedback always override this skill.