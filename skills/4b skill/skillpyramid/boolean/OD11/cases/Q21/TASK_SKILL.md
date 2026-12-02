# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes.

## Possible Strategies
Evaluate the three conditions in order:
1. Check if (Membership is Member AND Order via App) → "Double points"
2. Check if (Subtotal ≥ CNY 200 AND Store-brand item) → "CNY 20 off"
3. Check if Order on Saturday → "Free shipping"
If none apply, use "No promotion".

## Retrieved Lessons
- If (Membership is Member AND Order via App) → "Double points" (OD-od11-h18)
- If (Subtotal ≥ CNY 200 AND Store-brand item) → "CNY 20 off" (OD-od11-h04)
- If (Store-brand item AND Order on Saturday) → "Double points" (OD-od11-h07)
- If all conditions fail, default to "No promotion" (OD-od11-h16)

## Execution Checklist
1. **Check Membership and App Usage**: Is the customer a "Member" (b) and placed via the app (c)?  
   - If true → Apply "Double points".  
   - Else, proceed to next condition.

2. **Check Subtotal and Store-brand**: Is the subtotal ≥ CNY 200 (d) and includes a store-brand item (e)?  
   - If true → Apply "CNY 20 off".  
   - Else, proceed to next condition.

3. **Check Order Day**: Is the order placed on Saturday (f)?  
   - If true → Apply "Free shipping".  
   - Else → Apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify facts match the current order's attributes (e.g., "Third-party brands only" makes e false).  
- If conflicting evidence exists (e.g., "No promotion" in examples with true conditions), prioritize the framework's ordered evaluation over individual fact combinations.