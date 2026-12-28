# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order facts and condition evaluation.

## Possible Strategies
Evaluate the order facts in sequence against predefined conditions. The first true condition determines the promotion; otherwise, the default applies.

## Retrieved Lessons
- If the order is placed on Saturday (f), apply "Free shipping" (OD-od06-h16).
- If the customer is a member (b) and the subtotal ≥ CNY 200 (d), apply "Double points" (OD-od06-h05).
- If the order is a first order (a), apply "Double points" (OD-od06-h11).

## Execution Checklist
1. Check if the order is a first order (a): true → apply "Double points".
2. Check if the order is placed on Saturday (f): true → apply "Free shipping".
3. Check if the order includes a store-brand item (e) and is placed on Saturday (f): true → apply "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Cautions
- Ensure condition evaluation order is strictly followed.
- Verify all six facts are uniquely assigned across conditions.
- Current observations and environment feedback always override this skill.