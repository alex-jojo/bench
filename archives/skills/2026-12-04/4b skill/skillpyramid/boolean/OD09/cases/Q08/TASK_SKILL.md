# promotion-evaluation-framework

## Purpose
This skill evaluates order conditions to determine the applicable promotion based on the first true condition in a predefined sequence. TASK_CLASS: Promotion Selection HIGH_LEVEL_LOGIC: Check three ordered conditions in sequence. Apply the promotion corresponding to the first true condition. If none are true, use the default promotion. SUBGOALS: 1. Evaluate condition a (first order). 2. Evaluate condition b (membership). 3. Evaluate condition c (app). 4. Evaluate condition d (subtotal ≥ 200). 5. Evaluate condition e (store-brand item). 6. Evaluate condition f (Saturday/Sunday). SUCCESS_CRITERIA: Identify the first true condition in the sequence and map it to the corresponding promotion. If all are false, apply the default. RETRIEVED_LESSONS_TO_INTEGRATE: "cny-20-off-first-condition" (checks a, c, d), "OD-od09-h19" (checks d), "double-points-membership-first-condition" (checks b) CAUTIONS: Ensure conditions are evaluated in the correct order. Verify that all facts are accounted for exactly once across conditions and the default.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.