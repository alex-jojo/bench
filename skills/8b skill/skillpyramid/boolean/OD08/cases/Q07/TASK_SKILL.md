# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on evaluating conditions in sequence using order facts, with a default if none match.

## Possible Strategies
1. **Check Condition Order**: Evaluate conditions in sequence (a, b, c, d, e, f) as defined.
2. **Verify Facts**: Confirm which facts (a, b, c, d, e, f) are true for the current order.
3. **Apply Promotion Logic**: Use the first true condition to select the promotion. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od08-h17**: Feedback rules out "Double points", confirming other conditions must apply.
- **OD-od08-h02**: App (c) and subtotal (d) conditions are prioritized, but subtotal < 200 here.
- **OD-od08-h04**: Store-brand (e) condition is valid when other conditions fail, but this requires other conditions to be false.
- **OD-od08-h05**: If a (first order) and c (app) are true, the promotion is "CNY 20 off".

## Execution Checklist
1. **Verify Order Facts**:
   - a (first order): True (prior_completed_orders = 0)
   - b (membership): False (status = "Regular customer")
   - c (app): True (order_channel = "App")
   - d (subtotal ≥ 200): False (86 < 200)
   - e (store-brand): True (product_brands = "Includes a store-brand item")
   - f (Saturday/Sunday): False (order_day = "Wednesday")

2. **Condition Evaluation**:
   - **Condition 1**: (a and b and c) → False (b is false)
   - **Condition 2**: (d and e) → False (d is false)
   - **Condition 3**: f → False (f is false)

3. **Determine Promotion**:
   - All three conditions are false → Use default: **"No promotion"**

## Cautions
- **Condition Order Matters**: Ensure conditions are evaluated in the correct sequence.
- **Default Applicability**: Only use "No promotion" if all conditions are false.
- **Feedback Validity**: Incorrect feedback (e.g., "Double points" being wrong) rules out specific promotions but does not confirm others.
- **Fact Usage**: All six facts must be used exactly once across the three conditions.

Current observations and environment feedback always override this skill.