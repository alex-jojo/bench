# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions (a-f) in sequence to determine the first applicable promotion, using a default if no conditions match. This framework abstracts the common schema across all instance-specific promotion evaluation skills.

## Possible Strategies
Evaluate conditions in a predefined sequence, checking for the first true condition. If none match, apply the default "No promotion". Use retrieved lessons to infer condition prioritization based on historical examples.

## Retrieved Lessons
- promotion-condition-evaluation-framework: Provides hierarchical condition evaluation structure with explicit prioritization and fact usage rules.
- OD-od08-h12: Demonstrates that e (store-brand item) OR f (weekend order) triggers "Free shipping" when true.
- OD-od08-h01: Shows that c (app order) AND e (store-brand item) triggers "CNY 20 off" when both are true.

## Execution Checklist
1. **Parse Facts**: Map order details to binary facts (a-f):
   - a: prior_completed_orders = 0 → True
   - b: membership_status = "Member" → True
   - c: order_channel = "App" → True
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 → False (86)
   - e: product_brands = "Includes a store-brand item" → True
   - f: order_day = "Saturday" → True

2. **Evaluate Conditions in Order**:
   - **Condition 1**: Check if e (store-brand item) OR f (weekend order) is true. If true, apply "Free shipping".
   - **Condition 2**: If Condition 1 is false, check if c (app order) AND e (store-brand item) is true. If true, apply "CNY 20 off".
   - **Condition 3**: If Conditions 1-2 are false, check if a (first order) AND b (member) is true. If true, apply "Double points".

3. **Default Fallback**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure each of the six facts is used exactly once across conditions.
- Priority order of conditions must be strictly followed.
- Default promotion applies only when all three conditions are explicitly false.
- Historical examples suggest that conditions involving e and f may take precedence over others, but this depends on the instance-specific condition order.

Current observations and environment feedback always override this skill.