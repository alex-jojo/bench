# codeowner-determination

## Purpose
Determines the team owning a file based on its path using the repository's CODEOWNERS policy. TASK_CLASS: codeowner-determination HIGH_LEVEL_LOGIC: Analyze the file path against the defined conditions to determine the correct team. SUBGOALS: Check if the path satisfies any of the conditions (a, b, c, d, e, f) in order, then apply the corresponding team. SUCCESS_CRITERIA: Identify the correct team based on the first applicable condition or default. RETRIEVED_LESSONS_TO_INTEGRATE: CO-co02-h18 (path starts with sdk/tests/), CO-co02-h03 (payments directory), CO-co02-h11 (generated directory), CO-co02-h18 (v2 directory) CAUTIONS: Ensure conditions are evaluated in the specified order and that the default is applied when no conditions are met.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.