# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
Evaluate conditions in priority order:
1. Check if the order was placed on a weekend (f) and has a subtotal ≥ CNY 200 (d) → "CNY 20 off"
2. Check if the order includes a store-brand item (e) and the customer is a member (b) → "Double points"
3. Check if the order includes a store-brand item (e) and was placed on a weekend (f) → "Free shipping"
Default to "No promotion" if none apply.

## Retrieved Lessons
- promotion-determination-abstract-pattern: Core logic for evaluating conditions against facts.
- promotion-determination-condition-ordering: Prioritized evaluation approach with condition-specific promotions.
- OD-od07-h08: Weekend (f) + subtotal ≥ CNY200 (d) → "CNY 20 off".
- OD-od07-h05: Conditions like (b ∧ e) → "CNY 20 off" or other promotions, but requires verification.

## Execution Checklist
1. Parse order facts:
   - a: First order (prior_completed_orders = 0) → false
   - b: Membership status = "Member" → true
   - c: Order placed through app → false
   - d: Merchandise subtotal ≥ CNY 200 → true
   - e: Includes store-brand item → true
   - f: Order placed on Saturday/Sunday → true
2. Evaluate conditions in priority order:
   - Condition 1: (f AND d) → "CNY 20 off" (true)
   - If Condition 1 is true, apply "CNY 20 off".
   - If Condition 1 is false, check Condition 2: (b AND e) → "Double points".
   - If Condition 2 is false, check Condition 3: (e AND f) → "Free shipping".
   - If all conditions are false, apply "No promotion".
3. Confirm the promotion matches the first applicable condition or the default.

## Cautions
- Ensure each fact is used exactly once across conditions.
- Order of condition evaluation is critical (earlier conditions override later ones).
- Default promotion applies only when all three conditions fail.
- Avoid assuming promotions without verifying explicit conditions.

Current observations and environment feedback always override this skill.