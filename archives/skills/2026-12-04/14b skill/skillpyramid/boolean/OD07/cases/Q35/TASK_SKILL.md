# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions for customer orders using a structured framework that checks three ordered conditions with unique fact assignments, applying the first true condition or default if none match.

## Possible Strategies
Sequentially check three predefined conditions using the six unique order facts (a-f), applying the first true condition or default if none match. Each fact must be used exactly once across conditions.

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition checking with unique fact assignments ensures accurate promotion application.
- **OD-od07-h07**: When all facts are false (e.g., non-member, low subtotal, third-party brands, weekday order), the default "No promotion" applies.
- **sequential-promotion-evaluation-framework**: Abstracts the shared pattern of ordered condition checks with unique fact assignments.

## Execution Checklist
1. **Check condition 1**: Evaluate if its assigned facts are all true. For example, if condition 1 uses `d` (subtotal ≥ CNY 200) and `f` (weekend order), check if both are true.
2. **Check condition 2**: If condition 1 is false, evaluate its assigned facts. For example, if condition 2 uses `a` (first order) and `b` (member status), check if both are true.
3. **Check condition 3**: If conditions 1 and 2 are false, evaluate its assigned facts. For example, if condition 3 uses `c` (app order) and `e` (store-brand item), check if both are true.
4. **Apply default**: If all conditions are false, apply the default promotion "No promotion".

## Cautions
- Requires explicit condition definitions to map facts to promotions.
- Depends on accurate fact assignment across conditions.
- If all facts are false (e.g., non-member, low subtotal, third-party brands, weekday order), the default "No promotion" must be applied.

Current observations and environment feedback always override this skill.