# Promotion Evaluation Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts (a-f) to select the first applicable promotion from four options.

## Possible Strategies
1. Parse order facts into boolean variables (a-f)
2. Evaluate conditions in sequence: 
   - Condition 1: d AND e → "Double points"
   - Condition 2: a AND d → "CNY 20 off"
   - Condition 3: c AND f → "Free shipping"
3. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From OD-od02-h14: When d (subtotal ≥ 200) and e (store-brand item) are true, "Double points" applies even if other conditions (c, b) are false
- From OD-od02-h07: When a (first order) and d (subtotal ≥ 200) are true, "CNY 20 off" applies but only if d AND e are false
- From OD-od02-h13: When c (app) and f (weekend) are true, "Free shipping" applies regardless of other conditions

## Execution Checklist
1. Check if d (merchandise subtotal ≥ 200) and e (store-brand item) are both true:
   - If true → Apply "Double points"
2. If not, check if a (first order) and d (subtotal ≥ 200) are both true:
   - If true → Apply "CNY 20 off"
3. If not, check if c (app) and f (weekend) are both true:
   - If true → Apply "Free shipping"
4. If none of the above conditions are met → Apply "No promotion"

## Cautions
- Conditions must be evaluated in strict sequence (1 → 2 → 3)
- The default "No promotion" only applies if all three conditions are explicitly false
- The exact condition order and mapping to promotions must be validated against historical data
- Membership status (b) and order channel (c) only affect promotions through their inclusion in conditions

Current observations and environment feedback always override this skill.