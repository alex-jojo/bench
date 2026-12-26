# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the order's six boolean facts (a-f) against three ordered conditions to determine the first applicable promotion label, using the shared promotion-condition-evaluation framework.

## Possible Strategies
1. Check if the first condition (store-brand item) is true using fact e
2. If false, check the second condition (app + subtotal ≥200) using facts c and d
3. If false, check the third condition (first order + member + weekend) using facts a, b, and f
4. Apply the default "No promotion" if all conditions fail

## Retrieved Lessons
- **OD-od11-h09**: Free shipping applies when c (app) and d (subtotal ≥200) are both true
- **OD-od11-h05**: CNY 20 off applies when e (store-brand item) is true and evaluated first
- **OD-od11-h18**: Double points applies when e (store-brand) and f (weekend) are true in the third condition
- **promotion-condition-evaluation**: Conditions must use all six facts exactly once across the three conditions

## Execution Checklist
1. **Check Condition 1**: Verify if e (store-brand item) is true
   - If true: Apply "CNY 20 off" promotion
2. **If Condition 1 fails**: Check if c (app) and d (subtotal ≥200) are both true
   - If true: Apply "Free shipping" promotion
3. **If Condition 2 fails**: Check if a (first order), b (member), and f (weekend) are all true
   - If true: Apply "Double points" promotion
4. **If all conditions fail**: Apply "No promotion" as default

## Cautions
- The six facts must be used exactly once across the three conditions
- Condition order is critical - e must be evaluated first
- The default "No promotion" only applies if all three conditions fail
- Do not assume condition mappings from retrieved skills; rely on explicit fact evaluation

Current observations and environment feedback always override this skill.