# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially evaluating three conditions composed of six binary facts (a-f) using logical operators (AND/OR).

## Possible Strategies
Evaluate three ordered conditions using all six facts (a-f), with the first true condition dictating the outcome. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions. Conditions must use all six facts without overlap, and the first true condition determines the promotion.
- **structured-promotion-evaluation-pattern**: Abstract pattern for evaluating promotions using three ordered conditions and six binary facts. Conditions must be logically disjoint and evaluated in sequence.
- **OD-od10-h02**: If `e` (store-brand item) and `f` (weekend order) are true, prioritize promotions tied to those facts. Avoid assuming `a` (first order) alone triggers promotions.
- **OD-od10-h16**: If `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are both true, the promotion is "CNY 20 off".
- **OD-od10-h09**: Conditions may be structured as `a AND b`, `c AND d`, `e AND NOT f`. If all are false, default to "No promotion".

## Execution Checklist
1. **Map order facts to binary variables (a-f)**:
   - a: false (prior orders = 2)
   - b: false (membership = "Regular customer")
   - c: false (order channel = "Website")
   - d: true (subtotal = CNY 218 ≥ 200)
   - e: false (product brands = "Third-party brands only")
   - f: false (order day = "Wednesday")

2. **Evaluate conditions in order**:
   - **Condition 1**: `a AND b` → false (a is false)
   - **Condition 2**: `c AND d` → false (c is false)
   - **Condition 3**: `e AND NOT f` → false (e is false)

3. **Select first true condition or default**:
   - All conditions are false → apply default "No promotion".

## Cautions
- Ensure facts are mapped correctly to conditions and evaluated in strict order.
- Default applies only when all conditions are false.
- Conditions must use all six facts exactly once without overlap.
- Avoid assuming promotions based on untested combinations (e.g., `d` alone may not trigger a promotion unless explicitly mapped).

Current observations and environment feedback always override this skill.