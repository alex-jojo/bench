# Promotion Evaluation Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on sequential condition checks using the order facts and predefined condition order.

## Possible Strategies
Evaluate the three ordered conditions in sequence. The first true condition determines the promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- Use the condition-evaluation-in-order skill to check facts in sequence.
- Map the first true condition to its corresponding promotion label.
- Default to "No promotion" if all conditions are false.

## Execution Checklist
1. **Check if the customer has no prior orders (a)**: 
   - `prior_completed_orders` == 0 → "Double points"
2. **Check if the customer is a member (b)**: 
   - `membership_status` == "Member" → "CNY 20 off"
3. **Check if the order includes a store-brand item (e)**: 
   - `product_brands` == "Includes a store-brand item" → "Free shipping"
4. **If all conditions are false**, apply "No promotion".

## Cautions
- Conditions must be evaluated in the correct order.
- Ensure accurate mapping of facts to conditions.
- Default applies only when all conditions are false.