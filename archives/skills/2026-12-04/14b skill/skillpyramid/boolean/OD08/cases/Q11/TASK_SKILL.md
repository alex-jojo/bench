# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using facts a-f to select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"].

## Possible Strategies
1. Check if (d AND e) → "Free shipping" (from od-od08-h14-logic)
2. If false, check other conditions involving (a AND b) or (f)
3. Use default "No promotion" if all conditions fail

## Retrieved Lessons
- From od-od08-h14-logic: "Free shipping" applies when merchandise subtotal ≥ CNY 200 (d) AND order includes store-brand item (e)
- From od-od08-h06: Weekend orders with store-brand items (e AND f) also qualify for "Free shipping"
- From od-od08-h15: First-time members (a AND b) on weekends (f) should not trigger "Double points"

## Execution Checklist
1. Confirm d (subtotal ≥ CNY 200) is true (218 ≥ 200)
2. Confirm e (store-brand item) is true
3. Apply "Free shipping" as first condition (d AND e) is true
4. Do not evaluate other conditions since first condition is satisfied

## Cautions
- Must ensure each fact is used exactly once across conditions
- Order of condition evaluation is critical: first matching condition overrides others
- Default "No promotion" only applies if all conditions fail

Current observations and environment feedback always override this skill.