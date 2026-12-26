# Promotion Determination Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition hierarchy.

## Possible Strategies
1. Check if the order meets the first condition (a, c, e) → "Double points".
2. If not, check the second condition (b, c) → "CNY 20 off".
3. If not, check the third condition (d, e) → "Free shipping".
4. Default to "No promotion" if none apply.

## Retrieved Lessons
- **OD-od03-h16**: Apply "Double points" for first-order app orders with store-brand items.
- **OD-od03-h12**: Apply "CNY 20 off" for member-app orders.
- **OD-od03-h15**: Apply "Free shipping" for store-brand items with subtotal ≥ CNY 200.

## Execution Checklist
1. **Check condition 1**: Is the order a first order (a)? No (prior orders = 2).  
   - Skip to condition 2.
2. **Check condition 2**: Is the customer a member (b) and placed via app (c)? Yes (b = Member, c = App).  
   - Apply "CNY 20 off".
3. **Check condition 3**: Is the subtotal ≥ CNY 200 (d) and includes store-brand item (e)? Yes (d = 218, e = true).  
   - However, condition 2 already applies, so this step is skipped.

## Cautions
- Conditions must be evaluated in strict order.  
- Ensure all six facts (a-f) are accounted for across conditions.  
- Avoid conflicts between overlapping rules.  
- Current observations override this framework.