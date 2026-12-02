# Promotion Evaluation Based on Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on three sequential conditions involving unique customer facts, defaulting to "No promotion" if none are met.

## Possible Strategies
Evaluate the three conditions in order: 
1. Check if the first condition (e.g., a AND c) is met. 
2. If not, check the second condition (e.g., b AND d). 
3. If not, check the third condition (e.g., e AND f). 
4. If none are met, apply the default "No promotion".

## Retrieved Lessons
- **PROMOTION-EVALUATION-SEQUENTIAL-CONDITIONS**: Use sequential evaluation of conditions with distinct facts. 
- **OD-od10-h01**: If a, c, d, e are true but f or b are false, the default is "No promotion".
- **OD-od10-h16**: If e (store-brand item), d (subtotal ≥ 200), and f (Saturday) are true, apply "CNY 20 off".

## Execution Checklist
1. **Check Condition 1**: 
   - a (first order) = false (prior orders = 2)
   - c (app) = true
   - Result: Condition 1 (a AND c) is false.

2. **Check Condition 2**: 
   - b (membership) = false (Regular customer)
   - d (subtotal ≥ 200) = true
   - Result: Condition 2 (b AND d) is false.

3. **Check Condition 3**: 
   - e (store-brand item) = true
   - f (weekend) = false (order day = Wednesday)
   - Result: Condition 3 (e AND f) is false.

4. **Apply Default**: 
   - All conditions are false → "No promotion".

## Cautions
- Conditions must be evaluated in strict sequence. 
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions. 
- Verify that the order day (Wednesday) and membership status (Regular customer) are correctly applied. 
- If the order day were Saturday, Condition 3 (e AND f) would trigger "CNY 20 off".