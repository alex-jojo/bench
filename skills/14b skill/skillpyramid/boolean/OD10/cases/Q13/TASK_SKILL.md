# Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially evaluating three conditions composed of six binary facts (a-f) using logical operators (AND/OR).

## Possible Strategies
Evaluate three ordered conditions using all six facts (a-f) in sequence, applying the first true condition or default if all are false. Conditions must use all six facts exactly once without overlap.

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions. Conditions must use all six facts without overlap, and the first true condition dictates the outcome.
- **OD-od10-h02**: If `e` (store-brand item) and `f` (weekend order) are true, prioritize promotions tied to these factors. However, in this case, both are false.
- **OD-od10-h18**: If all three conditions are false, default to "No promotion". Verify that conditions use all six facts exactly once.

## Execution Checklist
1. **Parse Order Data**: Convert order details into binary facts:
   - a = false (prior orders = 2)
   - b = false (membership = "Regular customer")
   - c = false (order via Website)
   - d = false (subtotal = CNY 86)
   - e = false (third-party brands only)
   - f = false (order on Wednesday)

2. **Evaluate Conditions**: 
   - Condition 1: Check if any logical combination of facts (e.g., `a AND b`, `d AND e`, `c AND f`) is true. All are false.
   - Condition 2: If Condition 1 is false, evaluate a second combination (e.g., `d AND e`, `b AND c`, `e AND f`). All are false.
   - Condition 3: If Conditions 1 and 2 are false, evaluate a third combination (e.g., `e AND NOT f`, `d OR e AND f`). All are false.

3. **Apply Default**: Since all conditions are false, apply "No promotion".

## Cautions
- Requires explicit condition definitions to map facts to promotions; assumes conditions are pre-defined and ordered.
- Default only applies when all conditions are false.
- Ensure all six facts are used exactly once across the three conditions.

Current observations and environment feedback always override this skill.