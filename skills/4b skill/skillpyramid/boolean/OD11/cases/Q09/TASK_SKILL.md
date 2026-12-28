# determine-promotion-based-on-order-conditions

## Purpose
This skill determines the applicable promotion for an order based on specific conditions related to order attributes and day of the week. TASK_CLASS: Promotion Selection HIGH_LEVEL_LOGIC: Evaluate the order's attributes in sequence to determine the first applicable promotion. If none of the conditions are met, default to "No promotion". SUBGOALS: Check if the order meets the criteria for "Double points", "CNY 20 off", or "Free shipping" in order. If none apply, use the default. SUCCESS_CRITERIA: Identify the correct promotion label based on the order's attributes and the evaluation of conditions. RETRIEVED_LESSONS_TO_INTEGRATE: "OD-od11-h09" for Double points on first orders via app with subtotal ≥ CNY 200; "cny-20-off-store-brand" for CNY 20 off on store-brand items with sufficient subtotal; "OD-od11-h18" for Saturday promotions. CAUTIONS: Ensure conditions are evaluated in the specified order. Verify that all facts are used exactly once across the conditions.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.