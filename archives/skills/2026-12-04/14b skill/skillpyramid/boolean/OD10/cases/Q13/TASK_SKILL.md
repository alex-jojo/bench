# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order facts to determine the correct promotion from four options based on structured condition checks.

## Possible Strategies
1. Check if the merchandise subtotal meets the CNY 200 threshold (fact d)
2. Evaluate membership status (fact b) and store-brand item presence (fact e)
3. Consider order channel (fact c) and order day (fact f)
4. Apply the first matching condition or default if none match

## Retrieved Lessons
- From OD-od10-h10: When merchandise subtotal is below CNY 200 (d is false), the default "No promotion" applies even if other facts like membership status (b), store-brand items (e), or weekend orders (f) are true.
- From OD-od10-h15: Conditions like "first order AND subtotal ≥ CNY 200" (a AND d) trigger "Double points" if met.
- From OD-od10-h03: The combination of store-brand item (e) AND subtotal ≥ CNY 200 (d) triggers "CNY 20 off".

## Execution Checklist
1. Verify if the merchandise subtotal is at least CNY 200 (fact d)
   - If true, check for conditions involving d (e.g., e AND d for "CNY 20 off")
2. Check if the customer is a Member (fact b) and has prior orders (fact a)
   - If a is false (non-first order) and b is false (non-member), rule out promotions requiring these
3. Evaluate order channel (fact c) and order day (fact f)
   - These may be part of conditions but are less prioritized than d
4. If none of the three conditions are met, apply the default "No promotion"

## Cautions
- Conditions must be evaluated in strict order as defined by the task structure
- The six facts (a-f) are each used exactly once across the three conditions
- The default "No promotion" applies when all conditions fail, even if some individual facts are true

Current observations and environment feedback always override this skill.