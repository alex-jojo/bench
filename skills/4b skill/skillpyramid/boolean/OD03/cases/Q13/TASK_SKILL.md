# Promotion Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on order attributes and condition evaluation.

## Possible Strategies
Evaluate the three conditions in order. If none are met, apply the default promotion. Use the first true condition to determine the promotion.

## Retrieved Lessons
- If the order is a first order (a = true), the promotion is "Double points" (OD-od03-h14).
- If the order is placed on Saturday or Sunday (f = true), the promotion is "Free shipping" (OD-od03-h11).
- If the order includes a store-brand item (e = true), the promotion is "Double points" (OD-od03-h15).
- If none of the conditions are met, the default is "No promotion" (OD-od03-h07).

## Execution Checklist
1. Check if the customer is a first-order user (a = true). If true, apply "Double points".
2. Check if the order was placed on Saturday or Sunday (f = true). If true, apply "Free shipping".
3. Check if the order includes a store-brand item (e = true). If true, apply "Double points".
4. If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once across conditions.
- Prioritize condition order strictly as per the problem description.
- The default "No promotion" applies only when none of the three conditions are met.