# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition evaluated in sequence, using the provided order details.

## Possible Strategies
1. Check if the order meets the "Free shipping" criteria (app-based and store-brand item conditions).
2. Evaluate other conditions in sequence if "Free shipping" is not applicable.
3. Use "No promotion" as the default if no conditions are met.

## Retrieved Lessons
- **od-od06-h20**: Apply "Free shipping" when both app-based (c) and store-brand (e) conditions are true.
- **od-od06-h15**: Prioritize store-brand (e) over subtotal (d) and weekend (f) conditions for promotion selection.
- **od-od06-h09**: Use sequential condition evaluation with default "No promotion" if all conditions fail.

## Execution Checklist
1. **Check store-brand item (e)**: The order includes a store-brand item (e = true).
2. **Check app-based order (c)**: The order was placed through the app (c = true).
3. **Evaluate conditions in sequence**:
   - If both e (store-brand) and c (app) are true → Apply "Free shipping".
   - If e is true but c is false → Apply "Free shipping" (as per od-od06-h15).
   - If no conditions are met → Apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (e > d > f).
- "CNY 20 off" is explicitly excluded in this instance.
- Default to "No promotion" only if all conditions fail.

Current observations and environment feedback always override this skill.