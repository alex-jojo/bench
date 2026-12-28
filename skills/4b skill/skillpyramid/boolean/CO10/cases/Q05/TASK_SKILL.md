# codeowner-determination

## Purpose
Determine the team owning a file based on its path using repository-specific rules. TASK_CLASS: codeowner-inference HIGH_LEVEL_LOGIC: Analyze the file path against the repository's CODEOWNERS policy conditions in order of precedence. SUBGOALS: Check if the path starts with `sdk/tests/`, then check if the directory after `sdk/tests/` is `payments`, then check for other conditions. SUCCESS_CRITERIA: Assign the correct team label based on the first applicable condition or default. RETRIEVED_LESSONS_TO_INTEGRATE: CO-co10-h07 (tests directory overrides payments), CO-co10-h03 (tests directory is quality), CO-co10-h16 (tests directory implies quality) CAUTIONS: Ensure conditions are evaluated in the correct order; tests directory takes precedence over payments directory.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.