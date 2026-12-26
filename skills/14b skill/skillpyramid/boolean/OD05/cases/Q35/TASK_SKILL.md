# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## Possible Strategies
Evaluate conditions in sequence using the six distinct facts (a-f) with AND/OR logic. Apply the first true condition's mapped promotion. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- **promotion-condition-evaluator**: Evaluates three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion.
- **OD-od05-h08**: Confirms that (c AND f) triggers "CNY 20 off" when order is via App on weekend.
- **OD-od05-h17**: Confirms that (b AND d) triggers "Double points" for members with subtotal ≥ CNY 200.
- **OD-od05-h15**: Shows (b AND c) prioritizes "Double points" over (a AND d).
- **OD-od05-h14**: Suggests (d AND e) may trigger "Free shipping" when subtotal ≥ 200 and store-brand item present.
- **OD-od05-h02**: Confirms (a) alone triggers "Double points" for first-time orders.

## Execution Checklist
1. **Check Condition 1**: Evaluate (c AND f) → "CNY 20 off" if true.
   - Current order_channel = "Website" (c = false), so skip.
2. **Check Condition 2**: Evaluate (b AND d) → "Double points" if true.
   - membership_status = "Regular customer" (b = false), so skip.
3. **Check Condition 3**: Evaluate (d OR e) → "Free shipping" if true.
   - merchandise_subtotal = 86 (d = false), product_brands = third-party (e = false), so skip.
4. **Default**: If all conditions fail, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order.
- Each fact (a-f) is used exactly once across conditions.
- Promotion mappings are empirical and may require validation.
- Do not assume condition mappings without explicit evidence.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.