# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion based on the order's conditions.

## Possible Strategies
Evaluate the three conditions in order: 
1. Check if the order is a first order (a), placed via the app (c), and has a subtotal ≥ CNY 200 (d). 
2. If not, check if the order is placed via the app (c) and includes a store-brand item (e). 
3. If not, check if the subtotal is ≥ CNY 200 (d) and the order was placed on a weekend (f). 
Apply the first true condition or use the default "No promotion" if none are met.

## Retrieved Lessons
- **OD-od09-h06**: Apply "Double points" if the order is placed via the app (c) and includes a store-brand item (e), with membership status (b) checked first. 
- **OD-od09-h19**: Apply "CNY 20 off" if the order is a first order (a), placed via the app (c), and has a subtotal ≥ CNY 200 (d). 
- **cny-20-off-first-condition**: Check if a, c, and d are true and evaluated first to apply "CNY 20 off".

## Execution Checklist
1. **Check Condition 1**: 
   - Is the order a first order (a)? 
   - Is the order placed via the app (c)? 
   - Is the subtotal ≥ CNY 200 (d)? 
   - If all three are true, apply **"CNY 20 off"**. 
2. **Check Condition 2**: 
   - Is the order placed via the app (c)? 
   - Does it include a store-brand item (e)? 
   - If both are true: 
     - Check if the customer is a member (b). 
     - If membership is true and this condition is evaluated first, apply **"Double points"**. 
     - Else, apply **"Double points"**. 
3. **Check Condition 3**: 
   - Is the subtotal ≥ CNY 200 (d)? 
   - Is the order placed on a weekend (f)? 
   - If both are true, apply **"CNY 20 off"**. 
4. **Default**: If none of the above conditions are met, apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order (Condition 1 → Condition 2 → Condition 3). 
- Use the "CNY 20 off first condition" skill when a, c, and d are true. 
- If membership status (b) is true and this condition is first, prioritize "Double points". 
- If other conditions (a, d, f) are evaluated first, override accordingly. 
- Always verify that each condition is checked in sequence and that all six facts are used exactly once.