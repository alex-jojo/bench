# Promotion Chooser for Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on membership status, order channel, subtotal, and day of the week.

## Possible Strategies
Evaluate conditions in order of priority: (1) Member + app order → Double points. (2) Store-brand item + subtotal ≥200 → CNY 20 off. (3) Weekend order → Free shipping. Default to "No promotion" if none apply.

## Retrieved Lessons
- **OD-od05-h17**: Double points for Members via app, with fallback to Free shipping for weekends.
- **OD-od05-h14**: CNY 20 off for store-brand items with subtotal ≥200, with weekend promotions taking precedence.
- **OD-od05-h13**: Free shipping for weekend orders, with priority over other promotions.

## Execution Checklist
1. **Check if membership is "Member" (b = true)** and order was placed via app (c = true).  
   - **Current values**: b = true, c = false → Condition fails.  
2. **Check if order includes store-brand item (e = true)** and subtotal ≥200 (d = true).  
   - **Current values**: e = false, d = true → Condition fails.  
3. **Check if order is placed on weekend (f = true)**.  
   - **Current values**: f = false → Condition fails.  
4. **Default**: Apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order.  
- Ensure each fact (a, b, c, d, e, f) is used exactly once across conditions.  
- Environment feedback always overrides the skill.  
- "Free shipping" takes precedence over other promotions when applicable.  

Current observations and environment feedback always override this skill.