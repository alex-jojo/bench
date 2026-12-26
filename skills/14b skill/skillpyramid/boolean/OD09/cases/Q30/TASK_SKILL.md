# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate conditions in sequence using the following inferred structure:
1. Check for membership + app channel + weekend order (b AND c AND f)
2. Check for store-brand item + subtotal ≥ CNY200 (e AND d)
3. Check for first order + subtotal ≥ CNY200 (a AND d)

## Retrieved Lessons
- From OD-od09-h18: If b (Member), c (App), and f (Saturday) are true, apply "CNY 20 off"
- From OD-od09-h14: If b (Member) and d (subtotal ≥ 200) are true, apply "CNY 20 off"
- From OD-od09-h03: "Free shipping" may require e (store-brand) and f (weekend) but might need additional criteria like b (Member)

## Execution Checklist
1. Parse order facts:
   - a: false (prior orders = 2)
   - b: true (Member)
   - c: true (App)
   - d: false (subtotal = 86)
   - e: true (store-brand item)
   - f: true (Saturday)

2. Evaluate conditions in sequence:
   - Condition 1: b AND c AND f → true (Member + App + Saturday)
   - If true, apply "CNY 20 off" (from OD-od09-h18)
   - If false, check Condition 2: e AND d → false (store-brand item but subtotal < 200)
   - If false, check Condition 3: a AND d → false (first order is false)
   - If all conditions false, apply default "No promotion"

3. Final promotion selection:
   - First true condition (Condition 1) triggers "CNY 20 off"

## Cautions
- Must ensure all six facts are used exactly once across conditions
- Conditions must be evaluated in strict sequence
- Default promotion applies only when all conditions are false
- Historical feedback indicates "CNY 20 off" takes precedence over "Free shipping" when applicable

Current observations and environment feedback always override this skill.