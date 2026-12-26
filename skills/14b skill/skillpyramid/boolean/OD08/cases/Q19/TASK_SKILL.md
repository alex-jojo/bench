# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six structured facts (a-f) to determine the first matching promotion, with a default fallback if none apply.

## Possible Strategies
1. **Condition Prioritization**: Evaluate conditions in a predefined sequence (Condition 1 → Condition 2 → Condition 3)
2. **Fact Evaluation**: For each condition, check if its required facts are true
3. **Promotion Assignment**: Apply the first condition that evaluates to true
4. **Default Fallback**: If all conditions are false, apply the default "No promotion"

## Retrieved Lessons
- **promotion-condition-evaluation-framework**: Conditions must be evaluated in strict order; each of the six facts (a-f) must be used exactly once across the three conditions.
- **OD-od08-h12**: If an order includes a store-brand item (e) **and/or** was placed on a weekend (f), the promotion is **Free shipping**. This overrides other conditions.
- **OD-od08-h06**: If the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item (d AND e), apply "Free shipping".
- **OD-od08-h01**: If an order is placed via the **App** and includes a **store-brand item** (c AND e), apply "CNY 20 off".
- **OD-od08-h07**: Conditions involving `d` (subtotal ≥200) and `e` (store-brand item) take precedence over other combinations like `b` (Member) and `c` (App).
- **OD-od08-h14**: If an order includes a store-brand item **and** the merchandise subtotal is at least CNY 200 (d AND e), apply "Free shipping".

## Execution Checklist
1. **Check Condition 1**: Evaluate if `e OR f` (store-brand item or weekend order) is true. If true, apply "Free shipping".
2. **Check Condition 2**: If Condition 1 is false, evaluate if `d AND f` (subtotal ≥200 AND weekend order) is true. If true, apply "Free shipping".
3. **Check Condition 3**: If Conditions 1 and 2 are false, evaluate if `c AND e` (App order AND store-brand item) is true. If true, apply "CNY 20 off".
4. **Default Fallback**: If none of the above conditions are true, apply "No promotion".

## Cautions
- Conditions must be evaluated in the specified order; later conditions cannot override earlier matches.
- Each of the six facts (a-f) must be used exactly once across the three conditions.
- The default "No promotion" applies only when all three conditions are explicitly false.
- The exact logical structure of the three conditions is inferred from historical instances, but the agent must follow the prioritized sequence strictly.

Current observations and environment feedback always override this skill.