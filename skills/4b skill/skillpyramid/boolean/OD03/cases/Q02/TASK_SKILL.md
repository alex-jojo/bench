# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order attributes, checking conditions in sequence and using the first valid rule or defaulting to "No promotion".

## Possible Strategies
1. Check conditions in order: a (first order), b (membership), c (app), d (subtotal), e (store-brand item), f (day of week).
2. Apply the first true condition; if none are true, default to "No promotion".
3. Use retrieved lessons to prioritize conditions and map facts to promotions.

## Retrieved Lessons
- **OD-od03-h16**: "Double points" for first order (a), app (c), and store-brand item (e).
- **OD-od03-h12**: "CNY 20 off" for member (b) and app (c).
- **OD-od03-h15**: "Free shipping" for store-brand item (e) and subtotal (d) ≥ CNY 200.
- **OD-od03-h10**: "Double points" for store-brand item (e) when no higher-priority conditions apply.

## Execution Checklist
1. **Check a (first order)**: False (prior orders = 2).
2. **Check b (membership)**: False (Regular customer).
3. **Check c (app)**: True (order placed via app).
4. **Check d (subtotal ≥ CNY 200)**: False (subtotal = 86 CNY).
5. **Check e (store-brand item)**: True (includes store-brand item).
6. **Check f (Saturday/Sunday)**: False (order day = Wednesday).

**First true condition**: e (store-brand item). Apply "Double points" per OD-od03-h10.

## Cautions
- Conditions must be checked in strict order (a → b → c → d → e → f).
- Ensure "store-brand item" (e) is prioritized over other conditions when applicable.
- Verify that "Double points" is applied only when e is true and no higher-priority conditions (like "Free shipping") are met.
- Current observations and environment feedback always override this skill.