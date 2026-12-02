# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on specific conditions evaluated in sequence.

## Possible Strategies
Evaluate the six order facts (a-f) in order against three conditions. The first true condition determines the promotion; otherwise, use the default.

## Retrieved Lessons
- **OD-od07-h04**: If the order includes a store-brand item (e) and is placed on Saturday (f), apply "CNY 20 off".
- **OD-od07-h08**: If the order is placed via the app (c) and has a subtotal of at least CNY 200 (d), apply "CNY 20 off".
- **OD-od07-h01**: If the customer is a Member (b) and places the order via the App (c), apply "CNY 20 off".

## Execution Checklist
1. **Check Condition 1**: a (first order) and b (member) → "Double points"
   - If true, apply "Double points".
   - If false, proceed to next condition.
2. **Check Condition 2**: e (store-brand item) and f (Saturday) → "CNY 20 off"
   - If true, apply "CNY 20 off".
   - If false, proceed to next condition.
3. **Check Condition 3**: c (app) or d (subtotal ≥200) → "Free shipping"
   - If true, apply "Free shipping".
   - If false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order.
- Verify that each fact is uniquely assigned to a condition.
- If feedback contradicts expected outcomes, re-evaluate the conditions and facts.