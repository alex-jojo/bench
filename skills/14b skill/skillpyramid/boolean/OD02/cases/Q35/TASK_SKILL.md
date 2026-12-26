# Promotion Evaluation Based on Ordered Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using the provided facts to determine the first matching promotion. If none apply, use the default "No promotion".

## Possible Strategies
1. Check if the first condition (likely involving a AND d) is met.
2. If not, check the second condition (likely involving b AND c).
3. If not, check the third condition (likely involving e AND f).
4. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- From "ordered-condition-promotion-evaluation": Conditions must be evaluated in the exact predefined order, using all six facts exactly once across conditions.
- From "OD-od02-h08": Even if e (store-brand) and f (weekend) are true, promotions may not apply if other conditions are not met.
- From "OD-od02-h07": Conditions involving a (first order) and d (subtotal ≥200) take precedence when met.
- From "OD-od02-h14": Conditions involving d (subtotal ≥200) and e (store-brand) may trigger "Double points" if both are true.

## Execution Checklist
1. **Check Condition 1**: Is `a` (first order) AND `d` (subtotal ≥200) true? If yes, apply "CNY 20 off".
2. **Check Condition 2**: Is `b` (member) AND `c` (app) true? If yes, apply "Double points".
3. **Check Condition 3**: Is `e` (store-brand) AND `f` (weekend) true? If yes, apply "Free shipping".
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the exact order defined.
- Verify that each fact is used exactly once across conditions.
- The default "No promotion" is only applied if all three conditions are explicitly false.
- Do not assume conditions based on partial matches (e.g., e OR f alone may not trigger a promotion).

Current observations and environment feedback always override this skill.