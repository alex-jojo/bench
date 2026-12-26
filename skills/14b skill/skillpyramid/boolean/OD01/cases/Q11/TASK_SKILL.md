# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts to determine the first applicable promotion from four options.

## Possible Strategies
1. Check condition 1: First order (a) AND subtotal ≥ CNY 200 (d)
2. If false, check condition 2: Store-brand item (e) AND weekend order (f)
3. If false, check condition 3: Member (b) AND app order (c)
4. If all false, apply default "No promotion"

## Retrieved Lessons
- From **evaluate-ordered-promotion-conditions**: Conditions must be evaluated in strict order, with each fact used exactly once across conditions.
- From **OD-od01-h09**: "Double points" may require a (first order) + b (member), while "Free shipping" may require e (store-brand) + f (weekend).
- From **OD-od01-h13**: "CNY 20 off" may require c (app) + d (subtotal ≥200), but only if membership is not "Member".

## Execution Checklist
1. **Check condition 1**: Confirm a (prior_completed_orders = 0) AND d (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200). If true, apply "Double points".
2. **If condition 1 false**, check condition 2: Confirm e (product_brands includes store-brand) AND f (order_day is Saturday/Sunday). If true, apply "Free shipping".
3. **If condition 2 false**, check condition 3: Confirm b (membership_status = "Member") AND c (order_channel = "App"). If true, apply "CNY 20 off".
4. **If all conditions false**, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order; do not skip conditions even if later ones appear true.
- The order_channel fact (c) is "Website" in this case, so condition 3 (b AND c) will always be false.
- Default "No promotion" applies only when all three conditions are explicitly false.

Current observations and environment feedback always override this skill.