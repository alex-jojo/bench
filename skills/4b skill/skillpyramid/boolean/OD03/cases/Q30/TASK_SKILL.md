# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on the customer's order details, including membership status, order channel, subtotal, and day of the week.

## Possible Strategies
Evaluate the order against three conditions in sequence. The first condition that is met determines the promotion. If none are met, the default promotion is applied.

## Retrieved Lessons
- If the order is placed on Saturday (fact f) and none of the earlier conditions are met, the promotion is "Free shipping" (OD-od03-h11).
- If the customer is a member (fact b) and the order includes a store-brand item (fact e), the promotion is "CNY 20 off" (OD-od03-h04).
- If the order is placed on Saturday (fact f) and the subtotal is at least CNY 200 (fact d) and the order includes a store-brand item (fact e), the promotion is "Free shipping" (OD-od03-h15).

## Execution Checklist
1. **Check if the customer is a member (fact b) and the order includes a store-brand item (fact e):**  
   - If true, apply "CNY 20 off".
2. **Check if the order is placed on Saturday (fact f):**  
   - If true, apply "Free shipping".
3. **Check if the customer is a first-order customer (fact a) and the order includes a store-brand item (fact e):**  
   - If true, apply "Double points".
4. **If none of the above conditions are met, apply the default promotion "No promotion".**

## Cautions
- Ensure all facts are evaluated in the correct order as specified by the task.
- The default promotion is only applied if none of the conditions are met.
- The conditions and facts must be strictly evaluated based on the provided order details.