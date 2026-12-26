# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on order facts and a priority hierarchy of conditions.

## Possible Strategies
Use the shared condition evaluation framework with priority hierarchy:
1. Check for Member + weekend order (b AND f)
2. Check for Member + subtotal ≥ CNY 200 (b AND d)
3. Check for first order + subtotal ≥ CNY 200 + store-brand item (a AND d AND e)
Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- OD-od06-h05: Member + weekend orders trigger "Free shipping" with priority over other conditions
- OD-od06-h12: Subtotal ≥ 200 + store-brand item triggers "Free shipping"
- OD-od06-h16: Store-brand item + weekend order triggers "Free shipping"

## Execution Checklist
1. Check if the order is from a Member (b = true) and placed on weekend (f = true)
   - If true, apply "Free shipping" (priority condition 1)
2. If condition 1 is false, check if the order is from a Member (b = true) and subtotal ≥ CNY 200 (d = true)
   - If true, apply "CNY 20 off" (priority condition 2)
3. If conditions 1-2 are false, check if it's the customer's first order (a = true), subtotal ≥ CNY 200 (d = true), and includes store-brand item (e = true)
   - If true, apply "Double points" (priority condition 3)
4. If all conditions 1-3 are false, apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order
- Verify fact alignment with current order data (e.g., check that d is false in this case)
- The default is only applied when all three conditions explicitly fail

Current observations and environment feedback always override this skill.