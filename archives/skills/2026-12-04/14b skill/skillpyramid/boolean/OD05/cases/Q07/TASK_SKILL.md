# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate customer order facts (a-f) against a predefined promotion hierarchy to select the first matching promotion, defaulting to "No promotion" if no conditions match.

## Possible Strategies
1. Parse order facts (a-f) from input data
2. Evaluate conditions in predefined sequence (specific to store rules)
3. Apply first matching promotion from condition-to-promotion mapping
4. Default to "No promotion" if no conditions match

## Retrieved Lessons
- From **promotion-evaluation-abstract-framework**: Conditions must be evaluated in sequence with strict fallback to "No promotion" when all conditions fail.
- From **OD-od05-h07**: Fact d (subtotal ≥ CNY 200) alone is insufficient to trigger a promotion if other required conditions are not met.
- From **OD-od05-h13**: When d is true, "CNY 20 off" is applied as the first condition, overriding other true facts.

## Execution Checklist
1. **Parse order facts**:
   - a: prior_completed_orders = 0 → TRUE
   - b: membership_status = "Regular customer" → FALSE
   - c: order_channel = "App" → TRUE
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping = 86 → FALSE
   - e: product_brands = "Includes a store-brand item" → TRUE
   - f: order_day = "Wednesday" → FALSE

2. **Evaluate conditions in sequence**:
   - Condition 1: Likely (a AND d) → FALSE (d is false)
   - Condition 2: Possibly (b AND c) → FALSE (b is false)
   - Condition 3: Possibly (e OR f) → FALSE (f is false)

3. **Apply first matching promotion**:
   - No conditions match → Default to "No promotion"

## Cautions
- Must follow strict condition evaluation order as defined by store rules.
- Default to "No promotion" only when all conditions fail.
- Membership status "Regular customer" explicitly negates condition b.
- Fact d (subtotal ≥ CNY 200) alone is insufficient to trigger a promotion without additional conditions.

Current observations and environment feedback always override this skill.