# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in sequence, using the first true condition to determine the applicable promotion.

## Possible Strategies
1. Check if the order is a first-time purchase (a = true)
2. Verify if the order was placed via the app (c = true)
3. Confirm presence of store-brand items (e = true)
4. If all conditions are false, default to "No promotion"

## Retrieved Lessons
- When a customer has no prior orders (a = true) and ordered via the app (c = true), the promotion is "Double points" (OD-od05-h12).
- Store-brand items (e = true) may override other conditions if they are part of the evaluation sequence (OD-od05-h14).
- The default "No promotion" applies only if all conditions are false (OD-od05-h19).

## Execution Checklist
- Check if the order is a first-time purchase (prior_completed_orders = 0)
- Verify the order channel (order_channel = "App")
- Confirm if the order includes store-brand items (product_brands = "Includes a store-brand item")
- If none of the conditions are met, select "No promotion" as the default

## Cautions
- Ambiguity in condition-to-label mapping requires confirmation of condition order and exact promotion associations.
- The presence of multiple true conditions does not override the first true condition in the evaluation sequence.
- Feedback invalidates "No promotion" when any condition is true, but does not confirm which specific promotion applies.

Current observations and environment feedback always override this skill.