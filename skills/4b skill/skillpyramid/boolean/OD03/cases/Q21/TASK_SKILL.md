# promotion-condition-evaluator

## Purpose
Determines the applicable promotion based on order details using a sequential condition-check framework. TASK_CLASS: Promotion Selection HIGH_LEVEL_LOGIC: Evaluate conditions in order, applying the first valid rule. If none apply, use the default "No promotion". SUBGOALS: Check a (first order), then b and c (member/app), then d and e (subtotal/store-brand). If all false, default to "No promotion". SUCCESS_CRITERIA: Correctly identify the first applicable condition or default to "No promotion". RETRIEVED_LESSONS_TO_INTEGRATE: condition-based-promotion-hierarchy, OD-od03-h12, OD-od03-h15, OD-od03-h16 CAUTIONS: Ensure all six facts are used exactly once across conditions; prioritize condition order over individual fact truth.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.