# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions using ordered conditions composed of six binary facts (a-f) with a default fallback if all conditions fail.

## Possible Strategies
Evaluate three ordered conditions using the six binary facts (a-f), applying the first true condition. If none apply, use the default "No promotion".

## Retrieved Lessons
- **promotion-evaluation-logic**: Uses ordered conditions with six binary facts and default fallback.
- **OD-od03-h11**: Maps order metadata to promotion conditions, showing that order day (f) alone can trigger "Free shipping".
- **OD-od03-h04**: Indicates that "Free shipping" may apply when order is via app (c) and subtotal ≥ CNY 200 (d).

## Execution Checklist
1. Parse order metadata into binary facts:
   - a: First order (prior_completed_orders == 0) → true
   - b: Membership status is "Member" → true
   - c: Order placed through the app (order_channel == "App") → false (Website)
   - d: Merchandise subtotal ≥ CNY 200 → true (218)
   - e: Includes store-brand item → true
   - f: Order placed on Saturday or Sunday → true

2. Evaluate conditions in order:
   - **Condition 1**: f (order on Saturday/Sunday) → true → Apply "Free shipping"
   - **Condition 2**: c AND d (app + subtotal ≥ 200) → false (c is false)
   - **Condition 3**: a AND b (first order + member) → true, but Condition 1 already applies

3. If all conditions are false, apply default "No promotion".

## Cautions
- Ensure each of the six facts is used exactly once across conditions.
- Order of condition evaluation is critical for correct promotion selection.
- Default is only applied when all three conditions are false.

Current observations and environment feedback always override this skill.