# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on a priority hierarchy of conditions involving membership status, order channel, merchandise subtotal, and product brands.

## Possible Strategies
Use the shared condition evaluation framework to check three ordered conditions in sequence:
1. Check if the order qualifies for "CNY 20 off" via membership + sufficient subtotal + store-brand item
2. Check if the order qualifies for "Double points" via first order + sufficient subtotal + store-brand item
3. Check if the order qualifies for "Free shipping" via app placement + store-brand item or weekend placement

## Retrieved Lessons
- **OD-od06-h12**: Free shipping applies when merchandise subtotal ≥ CNY 200 AND order includes a store-brand item
- **free-shipping-for-app-store-brand**: Free shipping applies when order is placed via app AND includes a store-brand item
- **od-od06-h16**: Free shipping applies when order includes store-brand item AND is placed on weekend

## Execution Checklist
1. **Check Condition 1**: Is the customer a "Member" (b = true) AND merchandise subtotal ≥ CNY 200 (d = true) AND order includes store-brand item (e = true)? 
   - If yes → Apply "CNY 20 off"
   - If no → Proceed to Condition 2

2. **Check Condition 2**: Is this the customer's first order (a = true) AND merchandise subtotal ≥ CNY 200 (d = true) AND order includes store-brand item (e = true)?
   - If yes → Apply "Double points"
   - If no → Proceed to Condition 3

3. **Check Condition 3**: Is the order placed via app (c = true) AND includes store-brand item (e = true) OR placed on weekend (f = true)?
   - If yes → Apply "Free shipping"
   - If no → Apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order (Condition 1 > Condition 2 > Condition 3)
- Each of the six facts (a-f) must be used exactly once across all conditions
- Membership status must be "Member" (not "Regular customer") for Condition 1
- Merchandise subtotal (d) must be evaluated before checking store-brand item (e) in Conditions 1 and 2
- If Condition 3 uses (c AND e) OR f, ensure both parts are evaluated properly

Current observations and environment feedback always override this skill.