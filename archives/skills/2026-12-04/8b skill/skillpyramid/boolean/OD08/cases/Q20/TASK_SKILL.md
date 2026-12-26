# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions derived from order facts.

## Possible Strategies
Evaluate the three conditions in sequence using the order details. The first true condition determines the promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- If the customer is a member (b) and ordered via the app (c), the promotion is "CNY 20 off".
- If the customer has no prior orders (a) and is a member (b), the promotion is "Double points".
- If all conditions are false, the default is "No promotion".

## Execution Checklist
1. **Check Condition 1**: Is the customer's first order (a) and has a store-brand item (e)? If true, apply "Double points".
2. **Check Condition 2**: Is the customer a member (b) and ordered on a weekend (f)? If true, apply "Free shipping".
3. **Check Condition 3**: Did the customer order via the app (c) or has a subtotal ≥ CNY 200 (d)? If true, apply "CNY 20 off".
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order.
- Ensure the correct mapping between conditions and promotions based on the order facts.
- The exact condition structure is inferred from historical examples but may vary.

Current observations and environment feedback always override this skill.