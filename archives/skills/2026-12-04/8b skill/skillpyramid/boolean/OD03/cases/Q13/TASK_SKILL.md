# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on evaluated conditions and default rules.

## Possible Strategies
1. Evaluate conditions in the specified order.
2. Apply the first true condition's associated promotion.
3. Use the default promotion if all conditions are false.

## Retrieved Lessons
- If the merchandise subtotal meets or exceeds CNY 200 (condition d) and it is the first true condition, the promotion is "CNY 20 off" (OD-od03-h15).
- If a customer has no prior orders (a = true) and the other conditions are false, the promotion is "Double points" (OD-od03-h05).
- When multiple conditions are true, the first true condition determines the promotion (OD-od03-h20).
- If all conditions are false, the default promotion "No promotion" applies (OD-od03-h14).

## Execution Checklist
1. **Verify condition a**: Check if it's the customer's first order (prior_completed_orders = 0).  
   - Current order: prior_completed_orders = 2 → **False**.
2. **Check condition b**: Confirm membership status is "Member".  
   - Current status: "Regular customer" → **False**.
3. **Confirm condition c**: Determine if the order was placed through the app.  
   - Current channel: "Website" → **False**.
4. **Validate condition d**: Ensure subtotal ≥ CNY 200.  
   - Current subtotal: 86 CNY → **False**.
5. **Check condition e**: Identify if the order includes a store-brand item.  
   - Product brands: "Third-party brands only" → **False**.
6. **Determine condition f**: Check if the order was placed on Saturday/Sunday.  
   - Order day: "Wednesday" → **False**.

Since all conditions are false, apply the default promotion.

## Cautions
- Ensure conditions are evaluated in the exact specified order.
- The default "No promotion" applies only when all conditions are false.
- Avoid assuming condition mappings without explicit evidence.

Current observations and environment feedback always override this skill.