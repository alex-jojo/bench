# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions and the first true condition's mapping to a label.

## Possible Strategies
1. Evaluate conditions in sequence: 
   - **Condition 1**: Subtotal ≥ CNY 200 (d)
   - **Condition 2**: Store-brand item (e)
   - **Condition 3**: Weekend order (f)
2. If all conditions are false, apply the default "No promotion".
3. Prioritize conditions that combine multiple facts (e.g., d and f) over single-fact triggers.

## Retrieved Lessons
- **OD-od03-h20**: If the subtotal threshold (d) is the first true condition, the promotion is "CNY 20 off".
- **OD-od03-h15**: If the subtotal threshold (d) is the first true condition, the promotion is "Free shipping" (conflicting but resolved by prioritizing d over f).
- **OD-od03-h13**: Store-brand items (e) and subtotal ≥ CNY 200 (d) strongly suggest "CNY 20 off".

## Execution Checklist
- **Check Condition 1 (d)**: Subtotal ≥ CNY 200 → True (218 CNY). 
- **Check Condition 2 (e)**: Store-brand item → False (third-party brands only).
- **Check Condition 3 (f)**: Weekend order → False (Wednesday).
- **Apply Label**: Since Condition 1 (d) is true and overrides other conditions, select "CNY 20 off".

## Cautions
- Conditions must be evaluated in exact order. 
- "No promotion" only applies if all conditions are false. 
- Promotion mappings depend on condition order and truth values. 
- Conflicting evidence (e.g., d mapping to "Free shipping" vs. "CNY 20 off") is resolved by prioritizing d as the primary trigger.