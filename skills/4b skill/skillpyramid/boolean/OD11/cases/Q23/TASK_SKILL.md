# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion from the options: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on order details.

## Possible Strategies
1. Check if the order meets the conditions for "Double points" (Member and App usage).
2. Check if the order meets the conditions for "CNY 20 off" (subtotal ≥ CNY 200 and store-brand item).
3. Check if the order meets the conditions for "Free shipping" (placed on Saturday).
4. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- "CNY 20 off" applies when subtotal meets threshold and includes store-brand item.
- "Double points" applies for Member and App users.
- "Free shipping" applies for Saturday orders.
- Default is "No promotion" if none of the conditions are met.

## Execution Checklist
1. **Check Membership and App Usage**: If the customer is a Member (b) and placed the order through the app (c), apply "Double points".
2. **Check Subtotal and Store-Brand Item**: If the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e), apply "CNY 20 off".
3. **Check Order Day**: If the order was placed on Saturday (f), apply "Free shipping".
4. **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure the order details are correctly evaluated in the specified order (b and c, then d and e, then f).
- Verify that each of the six facts is used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.