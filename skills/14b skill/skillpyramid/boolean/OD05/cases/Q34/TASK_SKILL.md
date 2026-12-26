# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## Possible Strategies
Evaluate conditions in sequence using the six distinct facts (a-f). Each fact is used exactly once across conditions. The first true condition determines the promotion.

## Retrieved Lessons
- **OD-od05-h17** confirms that (b AND d) → "Double points" when a customer is a Member with subtotal ≥ CNY 200.
- **OD-od05-h08** shows that (c AND f) → "CNY 20 off" for app orders on weekends.
- **OD-od05-h14** and **OD-od05-h05** suggest (d AND e) → "Free shipping" for store-brand items with subtotal ≥ CNY 200.

## Execution Checklist
1. **Check Condition 1**: Evaluate if (b AND d) is true. If yes, apply "Double points".
2. **Check Condition 2**: If Condition 1 is false, evaluate if (c AND f) is true. If yes, apply "CNY 20 off".
3. **Check Condition 3**: If Conditions 1-2 are false, evaluate if (d AND e) is true. If yes, apply "Free shipping".
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Conditions are inferred from historical submissions and may require refinement with environment feedback.
- Ensure each fact (a-f) is used exactly once across conditions.
- Avoid assuming condition mappings without explicit validation from the current task's feedback.

Current observations and environment feedback always override this skill.