# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating order facts against prioritized conditions.

## Possible Strategies
Evaluate three prioritized conditions using logical combinations of order facts (a-f). If none apply, use the default "No promotion".

## Retrieved Lessons
- **promotion-application-logic**: Conditions must be evaluated in priority order with explicit fact combinations.
- **OD-od03-h20**: Conditions combining subtotal ≥ CNY 200 (d) and store-brand item (e) trigger "CNY 20 off".
- **OD-od03-h07**: Conditions requiring store-brand item (e) may be necessary for "Double points" despite other facts.

## Execution Checklist
1. **Check Condition 1**: If order was placed via app (c) AND subtotal ≥ CNY 200 (d), apply **"Free shipping"**.
2. **Check Condition 2**: If subtotal ≥ CNY 200 (d) AND includes store-brand item (e), apply **"CNY 20 off"**.
3. **Check Condition 3**: If first order (a) AND includes store-brand item (e), apply **"Double points"**.
4. **Default**: If all conditions fail, apply **"No promotion"**.

## Cautions
- Requires explicit condition definitions to function accurately.
- Assumes standard promotion logic when conditions are not explicitly provided.
- Membership status (b) and order channel (c) may influence conditions not directly tested here.

Current observations and environment feedback always override this skill.