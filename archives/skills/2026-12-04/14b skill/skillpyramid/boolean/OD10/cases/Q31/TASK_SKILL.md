# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from four options based on order facts and condition logic.

## Possible Strategies
Evaluate three ordered conditions using the six defined facts (a-f) to determine the first applicable promotion, defaulting to "No promotion" if none apply.

## Retrieved Lessons
- From OD-od10-h10: If merchandise subtotal is below CNY 200 (d is false), the default "No promotion" applies even if the customer is a Member (b), includes a store-brand item (e), and orders on a weekend (f).
- From OD-od10-h03: When e (store-brand item) and d (subtotal ≥ CNY 200) are both true, "CNY 20 off" applies.
- From OD-od10-h15: When a (first order) and d (subtotal ≥ CNY 200) are true, "Double points" applies.

## Execution Checklist
1. Check if the merchandise subtotal is at least CNY 200 (d). 
   - If true, proceed to check for combinations involving d with other facts.
   - If false, default to "No promotion" as per OD-od10-h10.
2. If d is true, evaluate combinations:
   - If e (store-brand item) is true, apply "CNY 20 off" (from OD-od10-h03).
   - If a (first order) is true, apply "Double points" (from OD-od10-h15).
3. If none of the conditions apply, use the default "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct sequence as per task structure.
- Verify that each fact is used exactly once across conditions.
- Confirm that the mapping between conditions and promotions is accurate based on retrieved lessons.

Current observations and environment feedback always override this skill.