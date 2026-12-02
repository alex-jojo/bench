# Promotion Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions, evaluating them in sequence and applying the first true condition's promotion. If none apply, default to "No promotion".

## Possible Strategies
1. Check if the order includes a store-brand item (e) - if true, apply "CNY 20 off".
2. If e is false, check if the subtotal meets the CNY 200 threshold (d) - if true, apply "CNY 20 off".
3. If both e and d are false, check if the order was placed on a weekend (f) - if true, apply "CNY 20 off".
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- Prioritize store-brand item (e) checks first, as it directly triggers "CNY 20 off".
- Use sequential evaluation of e → d → f to ensure compliance with condition order.
- Avoid assuming missing facts; rely strictly on provided order details.

## Execution Checklist
- Confirm the order includes a store-brand item (e): **True**
- Check subtotal meets CNY 200 threshold (d): **True**
- Verify order placed on weekend (f): **True**
- Apply "CNY 20 off" as the first true condition (e) is met.

## Cautions
- Ensure conditions are evaluated in exact order (e → d → f).
- Do not apply "Double points" or "Free shipping" unless explicitly triggered by other conditions.
- The default "No promotion" is only used when all conditions are false.