# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on three ordered conditions and a default, using all six boolean facts exactly once.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f) exactly once across conditions. Apply the first true condition; default to "No promotion" if all are false. Conditions are inferred from retrieved skill patterns.

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping applies when `d` (subtotal ≥ CNY200) and `e` (store-brand item) are true.
- **od-od08-h06**: Free shipping applies when `e` (store-brand item) and `f` (weekend order) are true.
- **od-od08-h17**: Conditions are (a AND c) → Free shipping, (b AND d) → Double points, (e OR f) → CNY 20 off.

## Execution Checklist
1. Map the six facts to three conditions, ensuring each fact is used exactly once.
2. Check conditions in order:
   - **Condition 1**: `e` (store-brand item) AND `f` (weekend order) → "Free shipping"
   - **Condition 2**: `b` (member) AND `c` (app order) → "Double points"
   - **Condition 3**: `e` OR `f` → "CNY 20 off"
3. If all conditions are false, apply the default "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions.
- The order of condition evaluation is critical; earlier conditions override later ones.
- Default applies only when all three conditions are false.
- The actual conditions may vary based on the store's configuration, but this skill assumes the conditions from od-od08-h17.

Current observations and environment feedback always override this skill.