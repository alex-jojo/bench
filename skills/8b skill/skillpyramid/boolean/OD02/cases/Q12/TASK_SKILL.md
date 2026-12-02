# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on order characteristics using a fixed condition evaluation priority sequence.

## Possible Strategies
1. Evaluate conditions in priority order: d (subtotal ≥200) > e (store-brand) > f (weekend) > a (first order) > b (membership) > c (app channel)
2. Apply the promotion corresponding to the first true condition
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- Use the fixed condition evaluation order from condition-evaluation-order to ensure consistency
- Apply "Double points" when app channel (c) is the first true condition after evaluating higher-priority conditions
- Apply "Free shipping" when order is placed on weekend (f) and higher-priority conditions (d/e) are false
- Use "CNY 20 off" when subtotal meets threshold (d) and no higher-priority conditions are met

## Execution Checklist
1. Check if d (subtotal ≥200) is true
   - Current subtotal: 86 CNY → false
2. Check if e (store-brand item) is true
   - Products: Third-party brands only → false
3. Check if f (weekend order) is true
   - Order day: Saturday → true
4. Apply promotion corresponding to first true condition (f)
   - According to condition-evaluation-order, f maps to "Double points"
5. Verify no higher-priority conditions (d/e) are true
   - Both d and e are false

## Cautions
- Strictly follow the d > e > f > a > b > c evaluation order
- Ensure all six facts are available for complete evaluation
- "Double points" applies when app channel (c) is the first true condition after evaluating higher-priority conditions
- "Free shipping" applies only when f is the first true condition and d/e are false
- Default to "No promotion" if all conditions are false

Current observations and environment feedback always override this skill.