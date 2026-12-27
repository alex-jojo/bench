# PromotionSelectorBasedOnSequentialConditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on sequential conditions that evaluate six distinct facts (a, b, c, d, e, f) exactly once. The first true condition determines the promotion; if none are true, the default is applied.

## Possible Strategies
1. Evaluate conditions in order: 
   - Condition 1: a AND c (first order AND app)
   - Condition 2: b AND d (membership AND subtotal ≥ 200)
   - Condition 3: e AND f (store-brand item AND weekend)
2. If all conditions are false, apply the default promotion "No promotion".

## Retrieved Lessons
- Use sequential condition evaluation with AND logic for each condition.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- Map conditions to promotions: "CNY 20 off" for d AND e, "Double points" for a AND b, "Free shipping" for c AND f.

## Execution Checklist
1. Check if a (first order) is true and c (app) is true → "Double points" if true.
2. If false, check if b (membership) is true and d (subtotal ≥ 200) is true → "CNY 20 off" if true.
3. If false, check if e (store-brand) is true and f (weekend) is true → "Free shipping" if true.
4. If all conditions are false, apply "No promotion".

## Cautions
- Ensure each fact is used exactly once across the three conditions.
- Verify the order of evaluation (a/c → b/d → e/f).
- Confirm the subtotal and store-brand item facts are correctly applied.
- If the order is through the website (c is false), the third condition (e AND f) will be false unless e is true and f is true.

Current observations and environment feedback always override this skill.