# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating ordered conditions and applying the first true condition's reward, using a shared condition evaluation process.

## Possible Strategies
Evaluate the three conditions in sequence: 
1. Check if the customer has no prior orders (a) and is a member (b) → "CNY 20 off"
2. Check if the order was placed through the app (c) and subtotal ≥ CNY 200 (d) → "Double points"
3. Check if the order includes a store-brand item (e) or was placed on a weekend (f) → "Free shipping"

Use "No promotion" as the default if all conditions fail.

## Retrieved Lessons
- **od-od10-h03**: Apply "CNY 20 off" when a (first order) and b (member) are true
- **od-od10-h13**: Prioritize app users (c) and store-brand items (e) for promotions
- **od-od10-h16**: Subtotal thresholds (d) trigger "CNY 20 off" when evaluated first
- **od-od10-h02**: Sequential condition evaluation is critical for promotion selection

## Execution Checklist
1. **Check Condition 1**: Is the customer's first order (a) AND a member (b)?  
   - Yes → Apply "CNY 20 off"  
   - No → Proceed to Condition 2

2. **Check Condition 2**: Was the order placed through the app (c) AND subtotal ≥ CNY 200 (d)?  
   - Yes → Apply "Double points"  
   - No → Proceed to Condition 3

3. **Check Condition 3**: Does the order include a store-brand item (e) OR was it placed on a weekend (f)?  
   - Yes → Apply "Free shipping"  
   - No → Apply default "No promotion"

## Cautions
- Conditions must be evaluated in the specified order
- Ensure all facts (a-f) are accounted for in the conditions
- Default "No promotion" applies only if all conditions fail
- Feedback ruling out "Double points" confirms the first true condition was not related to membership or first-order status

Current observations and environment feedback always override this skill.