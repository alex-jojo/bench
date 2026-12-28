# determine-file-team-by-path

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy. TASK_CLASS: path-based-ownership-determination HIGH_LEVEL_LOGIC: Analyze the file path against the specified conditions in order. Check if the directory after `sdk/src/` is `payments` (condition a). If not, check if the path starts with `sdk/tests/` (condition b). If not, check for `generated` (c), `v2` (d), or `models` (e) directories. If none match, use the default team. SUBGOALS: Check condition a, then b, then c, d, e in order. Apply the first true condition or default. SUCCESS_CRITERIA: Assign the correct team label based on the path's structure and conditions. RETRIEVED_LESSONS_TO_INTEGRATE: CO-co10-h12 (condition a takes precedence), CO-co10-h06 (v2 overrides a in some cases), CO-co10-h13 (generated/models override a). CAUTIONS: Ensure conditions are evaluated in strict order. Verify directory components at all depths, not just immediate parents.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.