# hotel-selection-based-on-conditions

## Purpose
This skill determines the appropriate hotel by evaluating the first true condition from a set of business trip criteria. TASK_CLASS: conditional-hotel-selection HIGH_LEVEL_LOGIC: Evaluate conditions a, b, c, d, e, f in order. Apply the first true condition's rule. If none are true, use the default. SUBGOALS: Check condition a (meeting time), then b (transport type), then c (stay duration), then d (arrival time), then e (first visit), then f (group size). SUCCESS_CRITERIA: Select the hotel based on the first applicable condition or default. RETRIEVED_LESSONS_TO_INTEGRATE: HT-ht03-h16 (a condition), train-arrival-hotel-selection (b condition), HT-ht03-h10 (d condition) CAUTIONS: Ensure conditions are evaluated in strict order. Verify all facts match the current trip details.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.