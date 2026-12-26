# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order by evaluating ordered conditions using customer order facts.

## Possible Strategies
Evaluate three ordered conditions using the six order facts (a-f), selecting the first matching promotion. If no conditions match, apply the default "No promotion".

## Retrieved Lessons
- **sequential-promotion-evaluation**: Provides the core logic of evaluating promotions based on ordered conditions and fact combinations.
- **OD-od01-h16**: Demonstrates how "CNY 20 off" applies when a (first order) and f (weekend) are true.
- **OD-od01-h13**: Shows that "CNY 20 off" can be triggered by c (app order) AND d (subtotal ≥ 200).
- **OD-od01-h12**: Indicates that e (store-brand item) can trigger "CNY 20 off", while d AND f can trigger "Free shipping".
- **OD-od01-h15**: Confirms "CNY 20 off" applies when b (Member) AND f (weekend) are true.
- **OD-od01-h17**: Shows "CNY 20 off" can be triggered by b (Member) AND d (subtotal ≥ 200).

## Execution Checklist
1. **Check Condition 1**: Evaluate the first condition (likely e AND f for "Free shipping" or a AND f for "CNY 20 off").
   - If true, apply the corresponding promotion.
2. **Check Condition 2**: Evaluate the second condition (likely b AND d for "CNY 20 off" or c AND d for "CNY 20 off").
   - If true, apply the corresponding promotion.
3. **Check Condition 3**: Evaluate the third condition (likely a AND c for "Double points").
   - If true, apply "Double points".
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- The exact conditions are inferred from examples and may not be explicitly documented.
- The order of conditions is critical; changing the sequence may alter the promotion outcome.
- Ensure that each condition uses distinct facts and that all six facts are used exactly once across the three conditions.
- The default "No promotion" applies only when all three conditions are false.

Current observations and environment feedback always override this skill.