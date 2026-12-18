# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating conditions in a specified order, applying the first true condition's mapped promotion, and defaulting to "No promotion" if none apply.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check each condition sequentially (a, b, c, d, e, f) as defined in the task structure.
2. **Map Conditions to Promotions**: Use historical feedback to infer which conditions map to which promotions (e.g., "Free shipping" for store-brand items or weekend orders, "CNY 20 off" for subtotals ≥ CNY 200).
3. **Default to "No promotion"**: If all conditions are false, select "No promotion".

## Retrieved Lessons
- **Condition e (store-brand item)** or **f (weekend)** → "Free shipping" (OD-od07-h14, OD-od07-h19).
- **Condition d (subtotal ≥ CNY 200)** → "CNY 20 off" (OD-od07-h02, OD-od07-h20).
- **Condition a (first order)** or **b (member)** → "Double points" (OD-od07-h09, OD-od07-h14).
- **Default** → "No promotion" if all conditions are false.

## Execution Checklist
1. **Check Condition a**: Is this the customer's first order?  
   - **True** → Proceed to map to "Double points" (if applicable).  
   - **False** → Continue to Condition b.
2. **Check Condition b**: Is the customer a member?  
   - **True** → Proceed to map to "Double points" (if applicable).  
   - **False** → Continue to Condition c.
3. **Check Condition c**: Was the order placed through the app?  
   - **True** → Proceed to map to "Double points" (if applicable).  
   - **False** → Continue to Condition d.
4. **Check Condition d**: Is the subtotal ≥ CNY 200?  
   - **True** → Select "CNY 20 off".  
   - **False** → Continue to Condition e.
5. **Check Condition e**: Does the order include a store-brand item?  
   - **True** → Select "Free shipping".  
   - **False** → Continue to Condition f.
6. **Check Condition f**: Was the order placed on Saturday/Sunday?  
   - **True** → Select "Free shipping".  
   - **False** → Default to "No promotion".

## Cautions
- **Condition Order Matters**: Conditions are evaluated in the order a → b → c → d → e → f. Ensure the correct sequence is followed.
- **Ambiguity in Mappings**: Some conditions (e.g., a, b) may map to multiple promotions. Use feedback to resolve conflicts.
- **Default Rule**: Only apply "No promotion" if all conditions are false.
- **Feedback-Driven Adjustments**: Historical feedback (e.g., "Double points" being incorrect) may invalidate assumed mappings. Re-evaluate conditions if feedback contradicts prior assumptions.

Current observations and environment feedback always override this skill.