# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order by sequentially evaluating three conditions composed of unique facts (a-f), applying the first matching promotion or default if none match.

## Possible Strategies
1. Evaluate conditions in predefined order using unique fact assignments
2. Check if any condition is satisfied by the current order facts
3. Apply the first true condition's promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- promotion-evaluation-logic: Sequential condition evaluation framework with unique fact assignments
- OD-od07-h03: Store-brand item + weekend order triggers "Free shipping"
- OD-od07-h18: Member status + subtotal ≥200 triggers "Free shipping"
- OD-od07-h09: Weekend order (f) can trigger "CNY 20 off" when store-brand item (e) is false

## Execution Checklist
1. Verify facts:
   - a: false (prior orders = 2)
   - b: true (Member)
   - c: true (App)
   - d: true (subtotal ≥200)
   - e: true (store-brand item)
   - f: true (Saturday)
2. Evaluate conditions in order:
   - Condition 1: e AND f → "Free shipping" (both true)
   - Condition 2: b AND d → "Free shipping" (both true)
   - Condition 3: (c OR a) → Not evaluated as Condition 1 is true
3. Apply first true condition: "Free shipping"

## Cautions
- Conditions must use unique facts (a-f) exactly once across all conditions
- Order of evaluation is critical - first true condition takes precedence
- Default applies only when all conditions are false
- Fact assignments must be consistent with the six-fact uniqueness constraint

Current observations and environment feedback always override this skill.