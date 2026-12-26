# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label by evaluating ordered conditions using the standardized hierarchy: first-order member status (a AND b), then store-brand subtotal (d AND e), then weekend app order (f AND c), defaulting to "No promotion" if none apply.

## Possible Strategies
Evaluate conditions in strict priority order using the shared promotion evaluation logic from retrieved skills. Check for a AND b first, then d AND e, then f AND c, applying the first matching promotion.

## Retrieved Lessons
- od-od09-h06: Prioritize a AND b → d AND e → f AND c evaluation sequence for promotion selection
- od-od09-h12: Confirm "No promotion" when d and e are false even if f and c are true
- od-od09-h18: "CNY 20 off" applies only when f AND c are true and no higher-priority conditions apply

## Execution Checklist
1. Check if a (first order) AND b (member) are both true:
   - If true, apply "Double points"
2. If not, check if d (subtotal ≥ 200) AND e (store-brand item) are both true:
   - If true, apply "Free shipping"
3. If not, check if f (weekend) AND c (app order) are both true:
   - If true, apply "CNY 20 off"
4. If none of the above conditions are met, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order (a AND b > d AND e > f AND c)
- Verify that each of the six facts (a-f) is used exactly once across conditions
- Confirm that the default "No promotion" is only applied when all conditions fail
- The current order has prior_completed_orders=2, making a=false

Current observations and environment feedback always override this skill.