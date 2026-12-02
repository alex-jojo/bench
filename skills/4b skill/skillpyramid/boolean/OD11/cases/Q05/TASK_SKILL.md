# Determine Promotion Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions, evaluating them in sequence.

## Possible Strategies
1. Check if the customer is a member (b) and placed via the app (c). If true, apply "Double points".
2. If the above is false, check if the subtotal is over CNY 200 (d) and includes a store-brand item (e). If true, apply "CNY 20 off".
3. If the above are false, check if the order was placed on Saturday (f). If true, apply "Free shipping".
4. If none of the above are true, apply "No promotion".

## Retrieved Lessons
- The combination of subtotal over CNY 200 and store-brand item typically triggers "CNY 20 off".
- Membership and app placement may trigger "Double points" if both are true.
- Saturday orders may trigger "Free shipping" if other conditions are not met.

## Execution Checklist
- Check if (b AND c): member and app. If true, select "Double points".
- Else, check if (d AND e): subtotal ≥ 200 and store-brand item. If true, select "CNY 20 off".
- Else, check if (f): order placed on Saturday. If true, select "Free shipping".
- Else, select "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order.
- Verify that each fact is used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.