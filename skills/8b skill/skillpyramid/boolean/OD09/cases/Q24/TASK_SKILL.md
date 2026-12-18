# Promotion Chooser by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a prioritized list of order facts.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if the order was placed on a weekend (f) or includes a store-brand item (e)
2. Verify if the subtotal meets the CNY 200 threshold (d) and was placed through the app (c)
3. Confirm if the customer is a member (b) or it's their first order (a)
Use "No promotion" as the default if all conditions are false.

## Retrieved Lessons
- When weekend (f) or store-brand (e) conditions are prioritized, apply "CNY 20 off" (from od-od09-h13)
- Subtotal ≥200 (d) triggers "CNY 20 off" if evaluated before other conditions (from od-od09-h14)
- Membership (b) or first order (a) qualify for "Double points" (from od-od09-h06)

## Execution Checklist
1. Check if the order was placed on Saturday/Sunday (f) - **True**
2. Check if the order includes store-brand items (e) - **False**
3. Check if subtotal ≥200 (d) - **False**
4. Check if order was placed through app (c) - **False**
5. Check if customer is a member (b) - **True**
6. Check if it's a first order (a) - **False**
7. If all conditions are false, apply default "No promotion"

## Cautions
- Conditions must be evaluated in the specified order
- Default applies only if all conditions are false
- Ensure correct mapping of order attributes to condition facts
Current observations and environment feedback always override this skill.