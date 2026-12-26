# Promotion Assignment via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate conditions in sequence using the six facts (a-f), prioritizing conditions that match the observed order attributes. Use the promotion-assignment-sequential-evaluation framework to structure checks.

## Retrieved Lessons
- **promotion-assignment-sequential-evaluation**: Sequential evaluation logic requires checking conditions in order, using each fact exactly once.
- **OD-od09-h03**: Fact parsing shows "Double points" can apply when a (first order), c (app), and e (store-brand) are true.
- **OD-od09-h14**: Subtotal ≥ CNY200 (d) combined with membership (b) triggers "CNY 20 off".
- **OD-od09-h15**: Confirms "Double points" applies when a (first order), c (app), and e (store-brand) are true.

## Execution Checklist
1. **Parse facts**:
   - a: `prior_completed_orders == 0` → True
   - b: `membership_status == "Member"` → False
   - c: `order_channel == "App"` → True
   - d: `merchandise_subtotal >= 200` → True
   - e: `Includes store-brand item` → True
   - f: `order_day is weekend` → False

2. **Evaluate conditions in sequence**:
   - **Condition 1**: `b AND d` → False (b is false)
   - **Condition 2**: `a AND c AND e` → True (a, c, e are true)
   - **Condition 3**: Not evaluated (Condition 2 is true)

3. **Select promotion**:
   - Condition 2 matches → Apply "Double points"

4. **Default fallback**: Only if all conditions fail → "No promotion"

## Cautions
- Ensure conditions are evaluated in strict order.
- Verify that each fact is used exactly once across conditions.
- Do not assume conditions beyond those explicitly defined in the task.
- Default to "No promotion" only when all conditions fail.

Current observations and environment feedback always override this skill.