# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating logical expressions composed of six binary facts (a-f), with the first true condition dictating the promotion outcome and a default fallback if all conditions fail.

## Possible Strategies
Evaluate conditions in predefined order, each being a logical expression of 1-3 facts. For each condition:
- Check if the logical expression evaluates to true
- If true, apply the corresponding promotion label
- Stop evaluation after the first true condition
If all conditions evaluate to false, apply the default "No promotion"

## Retrieved Lessons
- **promotion-evaluation-logic**: Provides the core logic of evaluating ordered conditions with binary facts and a default
- **OD-od03-h11**: Demonstrates handling of order day (Saturday) leading to "Free shipping"
- **OD-od03-h16**: Shows mapping between binary facts and promotion options
- **OD-od03-h03**: Confirms that when a, b, d, e are true but c, f false, default applies
- **OD-od03-h13**: Indicates that when c, d, e are true, "No promotion" is incorrect

## Execution Checklist
1. Parse order facts into binary variables a-f:
   - a: prior_completed_orders == 0
   - b: membership_status == "Member"
   - c: order_channel == "App"
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200
   - e: product_brands includes store-brand item
   - f: order_day is Saturday or Sunday
2. Evaluate conditions in order:
   - Condition 1: a AND b → "Double points"
   - Condition 2: e OR f → "Free shipping"
   - Condition 3: c AND d → "CNY 20 off"
3. If any condition is true, apply its corresponding promotion label
4. If all conditions are false, apply default "No promotion"

## Cautions
- Must ensure all six facts are used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion should only be applied when all conditions are explicitly false
- Environment feedback may override this skill if conditions differ from assumptions

Current observations and environment feedback always override this skill.