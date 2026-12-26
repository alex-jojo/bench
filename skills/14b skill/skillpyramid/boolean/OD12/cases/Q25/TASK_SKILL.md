# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by sequentially evaluating three predefined conditions based on order facts.

## Possible Strategies
1. Parse order facts into structured variables (a-f)
2. Evaluate conditions in sequence using fact values
3. Map first true condition to corresponding promotion
4. Apply default if all conditions fail

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict sequence, with the first true condition determining the promotion outcome.
- From **OD-od12-h12**: 
  - Condition 1: First order (a) AND membership is "Member" (b) → "Double points"
  - Condition 2: Order via app (c) AND subtotal ≥ CNY 200 (d) → "CNY 20 off"
  - Condition 3: Includes store-brand item (e) AND placed on weekend (f) → "Free shipping"
- From **OD-od12-h04**: Subtotal ≥ CNY 200 (d) is a key factor for "CNY 20 off" but requires a true first-order condition (a) to trigger in some cases.

## Execution Checklist
1. **Check Condition 1**: Is the customer's first order (a = true) AND membership status "Member" (b = true)? 
   - If true → Apply "Double points"
   - If false → Proceed to Condition 2
2. **Check Condition 2**: Was the order placed via app (c = true) AND subtotal ≥ CNY 200 (d = true)?
   - If true → Apply "CNY 20 off"
   - If false → Proceed to Condition 3
3. **Check Condition 3**: Does the order include a store-brand item (e = true) AND was placed on Saturday/Sunday (f = true)?
   - If true → Apply "Free shipping"
   - If false → Apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict sequence; do not skip or reorder them.
- Membership status "Regular customer" explicitly negates condition b.
- Order channel "Website" negates app-based condition c.
- Each of the six facts (a-f) is used exactly once across the three conditions.
- The default "No promotion" applies only when all three conditions are explicitly false.

Current observations and environment feedback always override this skill.