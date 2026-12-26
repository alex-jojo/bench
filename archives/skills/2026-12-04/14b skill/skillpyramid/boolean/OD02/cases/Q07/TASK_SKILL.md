# Promotion Logic Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on order facts (a-f) and three ordered conditions, applying the first true condition to select from four promotion options.

## Possible Strategies
1. Parse order facts against the six predefined conditions (a-f)
2. Evaluate conditions in sequence until the first true condition is found
3. Map the true condition to its corresponding promotion
4. Apply default if all conditions are false

## Retrieved Lessons
- **od-od02-h17**: Check for store-brand item (e) to apply "Free shipping" promotion
- **od-od02-h10**: Apply "CNY 20 off" for first-order customers (a) with subtotal ≥ CNY 200 (d)
- **check-subtotal-for-cny20-off**: Validate merchandise subtotal threshold for CNY 200

## Execution Checklist
1. **Check Condition 1**: (c AND e) → "Free shipping" if true
   - c: Order placed through app (true)
   - e: Includes store-brand item (true)
   - Result: True → Apply "Free shipping"
2. **If Condition 1 false**, check Condition 2: (a AND d) → "CNY 20 off" if true
   - a: First order (true)
   - d: Subtotal ≥ CNY 200 (false)
   - Result: False
3. **If Condition 2 false**, check Condition 3: (a AND b AND c) → "Double points" if true
   - b: Membership status is "Member" (false)
   - Result: False
4. **If all conditions false**, apply default: "No promotion"

## Cautions
- Ensure condition evaluation follows strict order (Condition 1 → 2 → 3)
- Verify that each of the six facts is used exactly once across conditions
- Handle membership status correctly: "Regular customer" makes fact b false
- The order day (f) is not used in this instance's conditions

Current observations and environment feedback always override this skill.