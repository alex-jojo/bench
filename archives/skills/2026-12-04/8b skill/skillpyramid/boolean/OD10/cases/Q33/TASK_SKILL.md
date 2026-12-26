# Promotion Selection via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the promotion based on sequential evaluation of three ordered conditions. Apply the promotion associated with the first true condition; if all are false, use the default.

## Possible Strategies
1. Evaluate conditions in the specified order: **d (subtotal ≥ CNY 200)** → **e (store-brand item)** → **f (weekend)**.
2. If **d is true**, apply **"CNY 20 off"**.
3. If **d is false**, check **e** or **f**.
4. If all conditions are false, default to **"No promotion"**.

## Retrieved Lessons
- **od-od10-h16**: Prioritize **d (subtotal ≥ CNY 200)** as the first condition. If true, apply **"CNY 20 off"**.
- **od-od10-h17**: Use **d (subtotal ≥ CNY 200)** as a key condition for **"CNY 20 off"**.
- **od-od10-h08**: Default to **"No promotion"** if all conditions fail.

## Execution Checklist
- **Check d**: Subtotal is CNY 218 (≥200) → **True**.
- **Check e**: Products are third-party brands → **False**.
- **Check f**: Order day is Wednesday → **False**.
- **Default**: All conditions false → **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order (d → e → f).
- Verify the subtotal and product brands match the conditions.
- If d is true, **"CNY 20 off"** is applied regardless of other conditions.

Current observations and environment feedback always override this skill.