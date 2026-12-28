# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's attributes evaluated in a specific sequence.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. Apply the promotion associated with the first true condition. If none are true, apply the default promotion.

## Retrieved Lessons
- If the customer is a first order (a = true), the promotion is "Double points".
- If the customer is a member (b = true), the promotion is "CNY 20 off".
- If the order was placed via the app (c = true), the promotion is "Free shipping".
- If the subtotal is ≥ CNY 200 (d = true), the promotion is "CNY 20 off".
- If the order includes a store-brand item (e = true), the promotion is "CNY 20 off".
- If the order was placed on Saturday or Sunday (f = true), the promotion is "Free shipping".

## Execution Checklist
1. Check if the customer is a first order (a): 
   - If true, apply "Double points".
   - If false, check if the customer is a member (b): 
     - If true, apply "CNY 20 off".
     - If false, check if the order was placed via the app (c): 
       - If true, apply "Free shipping".
       - If false, check if the subtotal is ≥ CNY 200 (d): 
         - If true, apply "CNY 20 off".
         - If false, check if the order includes a store-brand item (e): 
           - If true, apply "CNY 20 off".
           - If false, check if the order was placed on Saturday or Sunday (f): 
             - If true, apply "Free shipping".
             - If false, apply "No promotion".

## Cautions
- Conflicting condition mappings require strict order evaluation.
- Ensure all six facts are used exactly once across conditions.
- The correct label remains unknown if feedback is incorrect.