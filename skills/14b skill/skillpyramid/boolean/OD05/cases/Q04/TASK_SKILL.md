# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## Possible Strategies
Evaluate conditions in strict order using the following inferred structure:
1. **Condition 1**: (b AND d) → "Double points" (Member + subtotal ≥ 200)
2. **Condition 2**: (c AND f) → "CNY 20 off" (App + weekend order)
3. **Condition 3**: (d AND e) → "Free shipping" (subtotal ≥ 200 + store-brand item)

## Retrieved Lessons
- **OD-od05-h17** confirms that (b AND d) maps to "Double points" when applicable.
- **OD-od05-h08** shows that (c AND f) takes precedence over other conditions when true.
- **OD-od05-h05** indicates that (d AND f) might map to "Free shipping" but is not confirmed.

## Execution Checklist
1. **Check Condition 1**: Is the customer a Member (b) AND does the subtotal ≥ CNY 200 (d)? If true, apply **"Double points"**.
2. **Check Condition 2**: If Condition 1 is false, check if the order was placed via App (c) AND on a weekend (f). If true, apply **"CNY 20 off"**.
3. **Check Condition 3**: If Conditions 1-2 are false, check if subtotal ≥ CNY 200 (d) AND includes a store-brand item (e). If true, apply **"Free shipping"**.
4. **Default**: If all conditions fail, apply **"No promotion"**.

## Cautions
- Conditions must be evaluated in strict order. Earlier conditions override later ones.
- Each of the six facts (a-f) must be used exactly once across the three conditions.
- The exact mapping of conditions to promotions is inferred from historical submissions and may require further validation.

Current observations and environment feedback always override this skill.