# determine-file-owner-by-path

## Purpose
Determine the team owning a file based on its path using specified conditions. TASK_CLASS: codeownership HIGH_LEVEL_LOGIC: Evaluate the file path against conditions a, b, c, d, e, and default to select the correct team. SUBGOALS: Check if the path meets condition a (payments directory), b (starts with tests), c (generated directory), d (v2 directory), e (models directory), or default. SUCCESS_CRITERIA: Identify the first true condition and map it to the corresponding team. If none apply, use the default. RETRIEVED_LESSONS_TO_INTEGRATE: CO-co10-h18 (generated → core), CO-co10-h05 (tests → quality), CO-co10-h20 (payments → payments), CO-co10-h12 (v2 → sdk-tooling) CAUTIONS: Conditions must be evaluated in order. Ensure the path is split correctly and check for any overlapping conditions.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.