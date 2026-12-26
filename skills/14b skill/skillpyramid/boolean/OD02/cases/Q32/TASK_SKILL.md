# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate a sequence of three ordered conditions (each defined by specific fact combinations) to determine the first applicable promotion, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Evaluate the first condition using the six predefined facts (a-f).
2. If the first condition is false, evaluate the second condition.
3. If the second condition is false, evaluate the third condition.
4. If all three conditions are false, apply the default promotion.

## Retrieved Lessons
- **ordered-condition-promotion-evaluation** provides a structured pattern for evaluating conditions in a predefined order.
- **OD-od02-h14** highlights that conditions like `d AND e` (subtotal ≥ CNY 200 and store-brand item) may trigger "Double points".
- **OD-od02-h07** indicates that conditions like `a AND d` (first order and subtotal ≥ CNY 200) may trigger "CNY 20 off".
- **OD-od02-h13** suggests that conditions like `c AND f` (app and weekend) may trigger "Free shipping".
- **OD-od02-h05** implies that if only `d` is true, "Free shipping" may apply.

## Execution Checklist
1. **Check Condition 1**: Evaluate if the first condition (e.g., `a AND d`) is true.
   - If true, apply the corresponding promotion (e.g., "CNY 20 off").
2. **Check Condition 2**: If Condition 1 is false, evaluate the second condition (e.g., `d AND e`).
   - If true, apply the corresponding promotion (e.g., "Double points").
3. **Check Condition 3**: If Condition 2 is false, evaluate the third condition (e.g., `c AND f`).
   - If true, apply the corresponding promotion (e.g., "Free shipping").
4. **Default Promotion**: If all conditions are false, apply "No promotion".

## Cautions
- **Strict Order**: Conditions must be evaluated in the exact predefined order.
- **Fact Usage**: Each of the six facts (a-f) is used exactly once across the three conditions.
- **Default Logic**: The default "No promotion" is only applied if all three conditions are explicitly false.
- **Ambiguity**: If the exact conditions are unclear, prioritize promotions tied to `d` (subtotal ≥ CNY 200) unless contradicted by other facts.

Current observations and environment feedback always override this skill.