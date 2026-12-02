# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes.

## Possible Strategies
1. Check if the order meets condition a (first order). If true, apply "Double points".
2. If a is false, check if the customer is a "Member" and placed via the app (condition b). If true, apply "Double points".
3. If b is false, check if the subtotal is ≥ CNY 200 **and** includes a store-brand item (condition d and e). If true, apply "CNY 20 off".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od11-h18**: Member + app → "Double points" (but this case uses Website, so not applicable).
- **OD-od11-h08**: Subtotal ≥ 200 **and** store-brand item → "CNY 20 off" (applies here).
- **OD-od11-h04**: Store-brand item + Saturday → "CNY 20 off" (applies here, but overridden by subtotal condition).

## Execution Checklist
- **Check condition a**: Is this the customer's first order? No (2 prior orders).
- **Check condition b**: Is the customer a "Member" and placed via the app? No (placed via Website).
- **Check condition d and e**: Is the subtotal ≥ CNY 200 **and** includes a store-brand item? Yes (218 CNY and "Includes a store-brand item").
- **Apply promotion**: "CNY 20 off".

## Cautions
- Conditions must be evaluated in strict order. Prioritize the first true condition.
- Conflicting promotions (e.g., Saturday + store-brand) are resolved by the order of conditions.
- The order day (Saturday) is not a standalone trigger but may interact with other conditions.
- The default "No promotion" applies only when all three conditions are false.