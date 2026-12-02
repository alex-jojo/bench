# Determine Promotion Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions to determine the applicable promotion: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Check if the customer is a first order (a). If true, apply "Double points".
2. Check if the customer is a member (b) and placed the order through the app (c). If true, apply "Double points".
3. Check if the merchandise subtotal is at least CNY 200 (d) and includes a store-brand item (e). If true, apply "Free shipping".
4. If none of the above, check if the order was placed on a weekend (f). If true, apply "CNY 20 off". Otherwise, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h19**: "Double points" for (b and e).
- **OD-od01-h02**: "CNY 20 off" for (e and f).
- **OD-od01-h05**: "Free shipping" for (d).

## Execution Checklist
1. **Check if the customer is a first order (a)**:
   - If true → "Double points".
   - Else, proceed to next condition.
2. **Check if the customer is a member (b) and placed the order through the app (c)**:
   - If true → "Double points".
   - Else, proceed to next condition.
3. **Check if the merchandise subtotal is at least CNY 200 (d) and includes a store-brand item (e)**:
   - If true → "Free shipping".
   - Else, proceed to next condition.
4. **Check if the order was placed on a weekend (f)**:
   - If true → "CNY 20 off".
   - Else → "No promotion".

## Cautions
- Conditions must be evaluated in strict sequence. Default applies only when all three conditions are false.
- Ensure facts are correctly mapped to their respective conditions.
- Environment feedback always overrides this skill.