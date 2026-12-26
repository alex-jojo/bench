# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label based on ordered conditions and factual parameters of an order

## Possible Strategies
Evaluate three ordered conditions using the six provided facts, applying the first true condition; if none apply, use the default promotion. Conditions are logical combinations of facts (a-f) with each fact used exactly once across all conditions.

## Retrieved Lessons
- **sequential-promotion-evaluation**: Conditions must be evaluated in strict sequence. The first true condition determines the promotion. If no conditions are met, apply the default "No promotion".
- **OD-od01-h12**: When e (store-brand item) is false, check d (subtotal ≥ 200) AND f (weekend) for "Free shipping". This aligns with the condition structure where d and f are used together in the second condition.

## Execution Checklist
1. **Parse order facts**:
   - a: prior_completed_orders = 2 → false
   - b: membership_status = "Regular customer" → false
   - c: order_channel = "Website" → false
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 → true
   - e: product_brands = "Third-party brands only" → false
   - f: order_day = "Saturday" → true

2. **Evaluate conditions in sequence**:
   - **Condition 1**: e (store-brand item) → false
   - **Condition 2**: d AND f (subtotal ≥ 200 AND weekend) → true
   - **Condition 3**: (not explicitly defined, but based on retrieved skills, likely involves a AND c) → false

3. **Select first matching promotion**:
   - Condition 2 (d AND f) is true → apply "Free shipping"

4. **Default to no promotion** if no conditions match (not applicable here)

## Cautions
- Ensure each of the six facts is used exactly once across the three conditions.
- Conditions must be evaluated in strict order; changing the sequence may alter the promotion outcome.
- The exact structure of conditions is inferred from retrieved skills, but may vary slightly between instances.
- If the order of conditions is different, the result could change. Always verify the condition sequence for the specific instance.

Current observations and environment feedback always override this skill.