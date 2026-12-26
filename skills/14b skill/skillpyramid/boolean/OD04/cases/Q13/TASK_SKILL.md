# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct customer/order facts (a-f) to select the correct promotion from four options.

## Possible Strategies
1. Map order details to the six binary facts (a-f)
2. Evaluate conditions in sequence using fact combinations
3. Apply the first matching promotion or default to "No promotion"

## Retrieved Lessons
- From "promotion-rule-evaluation": Conditions must use distinct fact combinations with no overlap
- From "OD-od04-h18": All six facts must be used exactly once across conditions
- From "OD-od04-h17": Conditions likely use combinations like (a AND b), (c AND e), (d AND f)

## Execution Checklist
1. **Map facts**:
   - a = false (prior orders = 2)
   - b = false (membership = "Regular customer")
   - c = false (channel = "Website")
   - d = false (subtotal = 86 CNY)
   - e = false (brands = "Third-party only")
   - f = false (day = "Wednesday")

2. **Evaluate conditions**:
   - Condition 1: Likely requires (a AND c AND d) → false
   - Condition 2: Likely requires (e OR f) → false
   - Condition 3: Likely requires (b OR d) → false

3. **Apply default**: All conditions false → "No promotion"

## Cautions
- Membership status "Regular customer" explicitly negates fact b
- All six facts must be used across conditions (no repetition/omission)
- Default applies only when all three conditions are false

Current observations and environment feedback always override this skill.