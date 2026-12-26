# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
1. Check condition 1: a (first order) AND b (member status) → if true, apply "Double points".
2. If condition 1 fails, check condition 2: c (app channel) AND d (subtotal ≥ CNY 200) → if true, apply "CNY 20 off".
3. If condition 2 fails, check condition 3: e (store-brand item) OR f (weekend order) → if true, apply "Free shipping".
4. If all conditions fail, apply default "No promotion".

## Retrieved Lessons
- From **promotion-determination-abstract-pattern**: Conditions must be evaluated in sequence, with each fact used exactly once across conditions.
- From **promotion-determination-condition-ordering**: Condition priority determines promotion application (earlier conditions override later ones).
- From **OD-od07-h08**: Weekend (f) AND subtotal ≥200 (d) maps to "CNY 20 off".
- From **OD-od07-h13**: Member (b) AND weekend (f) triggers a promotion (not "No promotion").

## Execution Checklist
1. Verify a (prior_completed_orders = 0) and b (membership_status = "Member") → if true, select "Double points".
2. If condition 1 fails, verify c (order_channel = "App") AND d (merchandise_subtotal ≥ 200) → if true, select "CNY 20 off".
3. If condition 2 fails, verify e (product_brands includes store-brand) OR f (order_day = Saturday/Sunday) → if true, select "Free shipping".
4. If all conditions fail, select "No promotion".

## Cautions
- Ensure condition order is strictly followed; earlier conditions override later ones.
- Do not assume condition-to-promotion mappings not explicitly stated (e.g., "Double points" may require additional facts like app channel).
- If facts are ambiguous (e.g., multiple conditions could apply), prioritize the first matching condition in the ordered sequence.

Current observations and environment feedback always override this skill.