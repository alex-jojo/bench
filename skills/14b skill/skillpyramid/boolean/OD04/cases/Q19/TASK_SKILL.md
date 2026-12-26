# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions derived from six customer/order facts (a-f) to select the first applicable promotion from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Parse the order details to identify truth values for facts a-f
2. Evaluate three ordered conditions in sequence using the six facts
3. Apply the first true condition's associated promotion
4. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- **promotion-rule-evaluation**: Evaluate three ordered conditions using six customer/order facts to select the first applicable promotion.
- **promotion-evaluation-system-design**: Use three conditions derived from six facts with each fact used exactly once.
- **OD-od04-h18**: Use facts about order channel, membership status, and order day in condition evaluation.
- **OD-od04-h17**: Conditions likely include combinations like a AND b, c AND e, d AND f.
- **OD-od04-h09**: If b (Member) and f (weekend) are true, "Free shipping" applies and overrides other conditions.

## Execution Checklist
1. **Parse Facts**:
   - a = First order (prior_completed_orders = 0) → TRUE
   - b = Membership status is "Member" → TRUE
   - c = Order placed via app → TRUE
   - d = Subtotal ≥ CNY 200 (218) → TRUE
   - e = Store-brand item (Third-party brands only) → FALSE
   - f = Order placed on weekend (Saturday) → TRUE

2. **Evaluate Conditions**:
   - **Condition 1**: b AND f (Member + weekend) → TRUE
   - **Condition 2**: d AND NOT e (Subtotal ≥200 + no store-brand) → TRUE
   - **Condition 3**: a AND c (First order + app) → TRUE

3. **Apply Promotion**:
   - Condition 1 is TRUE → Apply "Free shipping" (as per OD-od04-h09)
   - If Condition 1 were FALSE, check Condition 2 (d AND NOT e) → "CNY 20 off"
   - If Condition 2 were FALSE, check Condition 3 (a AND c) → "Double points"
   - If all conditions FALSE → "No promotion"

## Cautions
- Ensure each of the six facts is used exactly once across conditions.
- The order of condition evaluation determines the outcome (first true condition wins).
- "Free shipping" takes precedence over "CNY 20 off" if both conditions are true (as seen in OD-od04-h09).
- Default to "No promotion" only when all conditions are false.

Current observations and environment feedback always override this skill.