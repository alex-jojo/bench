# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion for an order based on customer attributes, order details, and timing.

## Possible Strategies
Evaluate conditions in order of priority: first-order eligibility, member status, app usage, store-brand items, and day of week. Apply the first matching condition; otherwise use the default.

## Retrieved Lessons
- **cny-20-off-store-brand**: Applies "CNY 20 off" when the order subtotal meets the threshold and includes a store-brand item.
- **OD-od11-h01**: Evaluates promotions based on membership, app usage, store-brand items, and subtotal thresholds.
- **OD-od11-h09**: Applies "Double points" for first orders placed via app with subtotal ≥ CNY 200, with fallback to "CNY 20 off" for store-brand items.
- **OD-od11-h18**: Applies "Double points" for Member (b) and App (c) users, with fallback to "CNY 20 off" for qualifying store-brand items.

## Execution Checklist
1. **Check if the order includes a store-brand item (e) and subtotal ≥ CNY 200 (d)**:  
   - **d** = false (subtotal is 86 CNY) → condition fails.  
   - **e** = true → but **d** is false → "CNY 20 off" not applicable.

2. **Check if the customer is a member (b) and placed the order via app (c)**:  
   - **b** = false ("Regular customer") → condition fails.  
   - **c** = true → but **b** is false → "Double points" not applicable.

3. **Check if the order was placed on Saturday/Sunday (f)**:  
   - **f** = true (Saturday) → condition passes.  
   - Apply **"Free shipping"** promotion.

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify that each condition uses unique facts from the six provided.  
- Environment feedback always overrides the generated skill.  
- "Free shipping" is applied only if no higher-priority promotions are valid.  
- The default ("No promotion") is used only if all conditions fail.  

Current observations and environment feedback always override this skill.