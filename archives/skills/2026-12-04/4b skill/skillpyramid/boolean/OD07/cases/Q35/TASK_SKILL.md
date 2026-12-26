# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order attributes, evaluating conditions in sequence and applying the first true one.

## Possible Strategies
1. Check if the order meets condition 1 (a OR b).
2. If not, check condition 2 (c OR e).
3. If not, check condition 3 (d OR f).
4. If none are true, apply the default promotion.

## Retrieved Lessons
- Evaluate conditions in order: a OR b → Double points; c OR e → CNY 20 off; d OR f → Free shipping; default → No promotion.
- Use all six facts exactly once across the three conditions.

## Execution Checklist
1. Check if `a` (first order) is true or `b` (member) is true:
   - If true, apply "Double points".
   - Else, proceed.
2. Check if `c` (app) is true or `e` (store-brand item) is true:
   - If true, apply "CNY 20 off".
   - Else, proceed.
3. Check if `d` (subtotal ≥200) is true or `f` (Saturday/Sunday) is true:
   - If true, apply "Free shipping".
   - Else, apply "No promotion".

## Cautions
- Ensure all six facts are used exactly once across the three conditions.
- The order of evaluation is critical; conditions must be checked in sequence.
- Environment feedback always overrides this skill.