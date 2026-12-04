# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label (Double points, CNY 20 off, Free shipping, No promotion) based on structured conditions and order facts.

## Possible Strategies
Evaluate three ordered conditions using available facts, selecting the first true condition; apply default if all conditions fail. Conditions are derived from retrieved skills showing patterns like e AND d → "CNY 20 off" and a AND d → "Double points".

## Retrieved Lessons
- **OD-od10-h03**: Confirmed that e AND d (store-brand item + subtotal ≥ CNY 200) directly maps to "CNY 20 off".
- **OD-od10-h10**: Established that d (subtotal ≥ CNY 200) is a critical gatekeeper; if false, default applies even with other true facts.
- **OD-od10-h15**: Demonstrated that a AND d (first order + subtotal ≥ CNY 200) triggers "Double points" if applicable.

## Execution Checklist
1. **Check e AND d** (store-brand item + subtotal ≥ CNY 200):
   - In this case: e = true (Includes a store-brand item), d = true (218 ≥ 200) → **"CNY 20 off"** is a candidate.
2. **If first condition is false**, check next condition (e.g., a AND d or e AND f).
   - Here, a = false (prior orders = 2), f = false (order on Wednesday) → Skip.
3. **If all conditions are false**, apply default "No promotion".
   - In this case, the first condition (e AND d) is true, so default is not used.

## Cautions
- Conditions are evaluated in strict order; structure impacts outcome.
- Membership status is "Member" only if explicitly stated; "Regular customer" negates it.
- Default applies only when all three conditions are false.

Current observations and environment feedback always override this skill.