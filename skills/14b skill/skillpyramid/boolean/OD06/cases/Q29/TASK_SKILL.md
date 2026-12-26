# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered logical conditions to select the first applicable promotion from four options, with a fallback to "No promotion" if all conditions fail.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), applying the first true condition. If all conditions fail, use the default. Conditions likely map as:
1. `f` (weekend order) → "Free shipping"
2. `d AND e` (subtotal ≥200 + store-brand item) → "CNY 20 off"
3. `a AND b AND e` (first order + member + store-brand item) → "Double points"

## Retrieved Lessons
- **OD-od06-h15**: Prioritize checking `f` (weekend) first, as it directly conflicts with incorrect submissions. If true, "Free shipping" overrides other promotions.
- **OD-od06-h13**: When `d` and `e` are true, "CNY 20 off" applies, but only if earlier conditions (like `f`) are false.
- **OD-od06-h06**: The combination of `a`, `b`, and `e` triggers "Double points", but this requires membership status to be "Member" (not "Regular customer").

## Execution Checklist
1. **Check condition 1** (`f`): Is the order on Saturday/Sunday? If true → apply "Free shipping".
2. **Check condition 2** (`d AND e`): Is subtotal ≥ CNY 200 and includes store-brand item? If true → apply "CNY 20 off".
3. **Check condition 3** (`a AND b AND e`): Is this the first order, is the customer a "Member", and does it include a store-brand item? If true → apply "Double points".
4. **Default**: If all conditions are false → apply "No promotion".

## Cautions
- The order of conditions is critical. Earlier conditions override later ones.
- Membership status must be "Member" (not "Regular customer") for condition 3.
- The exact condition mappings are inferred from examples; environment feedback may refine this logic.
- Do not assume condition order unless explicitly validated by feedback.

Current observations and environment feedback always override this skill.