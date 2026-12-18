# Promotion Selection Based on Ordered Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating conditions with OR logic, using a default fallback when all conditions fail.

## Possible Strategies
Evaluate the three conditions in order using the order's facts. The first true condition determines the promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- **Promotion-ConditionEvaluator**: Conditions are evaluated in sequence, with each fact used exactly once across conditions.
- **Promotion-Evaluation-Workflow**: The default "No promotion" applies only when all conditions are explicitly false.
- **OD-od03-h18**: Confirms that the default applies when none of the three conditions are met.

## Execution Checklist
1. **Check facts**: 
   - a (first order): False (prior orders = 2)
   - b (membership): False ("Regular customer")
   - c (app): False (Website)
   - d (subtotal ≥200): False (86 CNY)
   - e (store-brand item): False (Third-party brands only)
   - f (Saturday): False (Wednesday)
2. **Evaluate conditions**:
   - Condition 1: (a OR b) → False
   - Condition 2: (c OR d) → False
   - Condition 3: (e OR f) → False
3. **Apply default**: All conditions are false → "No promotion"

## Cautions
- All facts are explicitly false in this case.
- The default "No promotion" is valid when all conditions are false.
- No condition combinations are satisfied here.

Current observations and environment feedback always override this skill.