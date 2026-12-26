# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
Evaluate conditions in sequence using the six facts (a-f). If none match, apply the default promotion.

## Retrieved Lessons
- **promotion-determination-abstract-pattern**: Evaluates three prioritized conditions using six factual observations to determine the applicable promotion.
- **promotion-determination-condition-ordering**: Determines promotion by evaluating three ordered conditions based on six facts, applying the first matching condition.
- **OD-od07-h05**: If none of the three conditions (first-time order, member + store-brand item, app + subtotal ≥ CNY200 + weekend) are met, apply "No promotion".
- **OD-od07-h17**: If all three conditions fail, the default promotion may be "CNY 20 off" depending on instance-specific rules.
- **OD-od07-h10**: When weekend (f=T) but subtotal < CNY200 (d=F), and no other conditions apply, default to "No promotion".

## Execution Checklist
1. Parse order details into six boolean facts:
   - a: prior_completed_orders == 0? (False)
   - b: membership_status == "Member"? (False)
   - c: order_channel == "app"? (False)
   - d: merchandise_subtotal >= 200? (False)
   - e: product_brands include store-brand? (False)
   - f: order_day is Saturday/Sunday? (True)
2. Evaluate three ordered conditions using these facts:
   - Condition 1: a (first-time order) → "Double points"
   - Condition 2: b ∧ e (member + store-brand item) → "CNY 20 off"
   - Condition 3: c ∧ d ∧ f (app + subtotal ≥200 + weekend) → "Free shipping"
3. If none of the conditions are met, apply the default promotion:
   - Based on OD-od07-h05 and OD-od07-h10, default is "No promotion".

## Cautions
- Conditions are ordered and must be evaluated in sequence.
- Each of the six facts is used exactly once across the three conditions.
- The default "No promotion" applies if all three conditions fail.
- Environment feedback may override this skill if conditions are redefined in new instances.

Current observations and environment feedback always override this skill.