# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion by evaluating conditions in a fixed order and applying the first true condition's mapped promotion, defaulting to "No promotion" if none are met.

## Possible Strategies
1. Evaluate conditions in the order: **c (app) > d (subtotal ≥200) > f (weekend)**.
2. Apply the first true condition's promotion.
3. Use "No promotion" as the default if all conditions are false.

## Retrieved Lessons
- **od-od11-h18**: "Double points" applies when **c (app)** and **e (store-brand)** are true. However, **e is false** in this case.
- **od-od11-h07**: "Free shipping" applies when **e (store-brand)** and **f (weekend)** are true. Since **e is false**, this condition is not met.
- **condition-order-prioritization-schema**: Conditions are evaluated in a fixed order, with **c (app)** mapped to "Free shipping" and **d (subtotal ≥200)** mapped to "CNY 20 off".

## Execution Checklist
1. **Check if c (app) is true**:
   - The order was placed via the app (**c = true**).
   - Apply "Free shipping" as the promotion.
2. **If c is false, check d (subtotal ≥200)**:
   - The subtotal is **218 ≥ 200** (**d = true**).
   - Apply "CNY 20 off" as the promotion.
3. **If d is false, check f (weekend)**:
   - The order was placed on **Saturday** (**f = true**).
   - Apply "No promotion" as the promotion.
4. **If all conditions are false, default to "No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order: **c > d > f**.
- Verify that **e (store-brand)** is false, which excludes "Double points" and "Free shipping" via e+f.
- The default "No promotion" is only used if all three conditions are false.
- Confirm that **c (app)** being true directly maps to "Free shipping" based on the schema.

Current observations and environment feedback always override this skill.