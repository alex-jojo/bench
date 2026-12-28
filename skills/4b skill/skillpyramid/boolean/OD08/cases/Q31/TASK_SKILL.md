# Promotion Selection for Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied to an order based on the given conditions and facts.

## Possible Strategies
Evaluate the order's attributes against the three conditions in sequence. The first true condition determines the promotion. If none are true, apply the default promotion.

## Retrieved Lessons
- **OD-od08-h07**: Applies "Free shipping" when order is placed on Saturday/Sunday (f).
- **OD-od08-h03**: Applies "Free shipping" when subtotal ≥ 200 and order not placed via app.
- **OD-od08-h14**: Applies "Free shipping" when merchandise subtotal ≥ 200.
- **Condition-Order-Driven Promotion Assignment**: Delegates sequential condition evaluation to a lower-level promotion assessment skill.

## Execution Checklist
1. **Check Condition a**: Is the order the customer's first order (prior_completed_orders = 0)?  
   - **True**: Apply "Double points" (common for first orders).  
   - **False**: Proceed to check Condition b.

2. **Check Condition b**: Is the customer a member (membership_status = "Member")?  
   - **True**: Apply "Double points" (common for members).  
   - **False**: Proceed to check Condition c.

3. **Check Condition c**: Was the order placed through the app (order_channel = "App")?  
   - **True**: Apply "Double points" (common for app orders).  
   - **False**: Proceed to check Condition d.

4. **Check Condition d**: Is the merchandise subtotal ≥ CNY 200?  
   - **True**: Apply "CNY 20 off" (common for high subtotal).  
   - **False**: Proceed to check Condition e.

5. **Check Condition e**: Does the order include a store-brand item (product_brands = "Includes a store-brand item")?  
   - **True**: Apply "CNY 20 off" (common for store-brand items).  
   - **False**: Proceed to check Condition f.

6. **Check Condition f**: Was the order placed on Saturday or Sunday (order_day = "Saturday" or "Sunday")?  
   - **True**: Apply "Free shipping" (common for weekend orders).  
   - **False**: Apply "No promotion" (default).

## Cautions
- Ensure the order's attributes are evaluated in the correct sequence (a → b → c → d → e → f).  
- If multiple conditions are true, the first one in the sequence takes precedence.  
- The default "No promotion" is applied only when all conditions are false.  
- Use the provided allowed labels: ["Double points", "CNY 20 off", "Free shipping", "No promotion"].