# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions to determine the applicable promotion based on a sequential check of prioritized conditions and a default fallback.

## Possible Strategies
1. Check if the order meets any of the three prioritized conditions (membership status, Saturday placement, or subtotal ≥ CNY 200).
2. Apply the corresponding promotion for the first true condition.
3. Use the default promotion ("No promotion") if none of the conditions are met.

## Retrieved Lessons
- **od-od09-h11**: "Double points" is applied when both membership (b) and subtotal ≥ CNY 200 (d) are true.
- **od-od09-h08**: "CNY 20 off" is applied when the order is placed via the app (c) and subtotal ≥ CNY 200 (d).
- **od-od09-h01**: Saturday (f) is a condition that may trigger a promotion if other conditions are not met.

## Execution Checklist
1. **Check Membership (b)**: Is the customer a member?  
   - If **true**, proceed to check if subtotal ≥ CNY 200 (d).  
     - If **true**, apply "Double points".  
     - If **false**, continue to next condition.  
   - If **false**, continue to next condition.  

2. **Check Saturday (f)**: Was the order placed on Saturday?  
   - If **true**, apply "Free shipping".  
   - If **false**, continue to next condition.  

3. **Check Subtotal ≥ CNY 200 (d)**: Is the subtotal ≥ CNY 200?  
   - If **true**, apply "CNY 20 off".  
   - If **false**, continue to default.  

4. **Default**: If none of the conditions are met, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (b → f → d).  
- Do not override the default if no conditions are met.  
- Verify that promotions are applied based on the first true condition.  
- If feedback indicates an incorrect label, re-evaluate the condition order and promotion mappings.  

Current observations and environment feedback always override this skill.