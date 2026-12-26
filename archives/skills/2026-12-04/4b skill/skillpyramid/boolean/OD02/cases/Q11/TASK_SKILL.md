# Promotion Assignment Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on predefined conditions evaluated in sequence.

## Possible Strategies
1. Check if the order meets condition 1 (e.g., weekend + store-brand item). If true, apply "Double points".
2. If condition 1 is false, check if the order meets condition 2 (e.g., subtotal ≥ CNY 200). If true, apply "CNY 20 off".
3. If conditions 1 and 2 are false, check if the order meets condition 3 (e.g., app + store-brand item). If true, apply "Free shipping".
4. If none of the conditions are true, apply "No promotion".

## Retrieved Lessons
- **OD-od02-h11**: "Double points" for store-brand + weekend.
- **OD-od02-h10**: "CNY 20 off" for subtotal ≥ 200.
- **OD-od02-h12**: "Free shipping" for app + store-brand.

## Execution Checklist
1. **Check condition 1**: Is the order placed on a weekend (f) and includes a store-brand item (e)?  
   - In this case: f = true, e = true → **Condition 1 is true** → Apply "Double points".
2. **Check condition 2**: Is the subtotal ≥ CNY 200 (d)?  
   - d = true, but condition 1 already triggered → **Skipped**.
3. **Check condition 3**: Is the order placed through the app (c) and includes a store-brand item (e)?  
   - c = false → **Condition 3 is false**.
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order (1 → 2 → 3).
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.