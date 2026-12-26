# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate conditions in sequence using fact combinations. Each of the six facts (a-f) is used exactly once across the three conditions. The first true condition determines the promotion, with "No promotion" as the default if all conditions fail.

## Retrieved Lessons
- **promotion-assignment-sequential-evaluation**: Provides framework for ordered condition evaluation with strict priority.
- **OD-od09-h14**: Confirmed "CNY 20 off" applies when membership (b) and subtotal ≥ CNY200 (d) are both true.
- **OD-od09-h12**: Indicates "Double points" may apply when membership (b) is true but other conditions are false.
- **OD-od09-h03**: Shows "CNY 20 off" can be triggered by a AND d, but requires checking if higher-priority conditions apply first.

## Execution Checklist
1. Parse order attributes into facts a-f:
   - a: prior_completed_orders == 0 (false)
   - b: membership_status == "Member" (true)
   - c: order_channel == "App" (true)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true)
   - e: product_brands contains "store-brand" (false)
   - f: order_day is Saturday/Sunday (false)

2. Evaluate conditions in sequence:
   - **Condition 1**: b AND d → "CNY 20 off" (both true → matches OD-od09-h14)
   - **Condition 2**: a AND d → "CNY 20 off" (a false → skip)
   - **Condition 3**: c AND e → "Free shipping" (e false → skip)

3. Apply first true condition or default:
   - Condition 1 is true → apply "CNY 20 off"

## Cautions
- Must ensure each fact is used exactly once across conditions.
- Order of condition evaluation is critical; higher-priority conditions must be checked first.
- Default "No promotion" only applies if all conditions fail.
- Avoid assuming conditions based on untested fact combinations (e.g., e AND f without b).

Current observations and environment feedback always override this skill.