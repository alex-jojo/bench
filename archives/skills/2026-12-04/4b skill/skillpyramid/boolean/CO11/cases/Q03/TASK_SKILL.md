# determine-file-team-by-path

## Purpose
Determines the team ownership based on the file path structure, prioritizing the presence of the `payments` directory after `sdk/src/` or `sdk/tests/` using a reusable module identifier. TASK_CLASS: CODEOWNERS_DETERMINATION HIGH_LEVEL_LOGIC: Analyze the file path to identify the first applicable condition (a, b, c, d, e, f) and assign the corresponding team. Conditions are evaluated in order, with the default used if none apply. SUBGOALS: 1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). 2. Check if the path starts with `sdk/tests/` (condition b). 3. Check for the presence of `generated` as a directory component (condition c). 4. Check for the presence of `v2` as a directory component (condition d). 5. Check for the presence of `models` as a directory component (condition e). 6. Check if the filename ends with `.py` (condition f). SUCCESS_CRITERIA: Assign the team based on the first true condition. If none apply, use the default team. RETRIEVED_LESSONS_TO_INTEGRATE: - CO-co11-h15: Prioritizes `payments` directory after `sdk/src/` or `sdk/tests/`. - CO-co11-h11-revised: Overrides other conditions with `payments` directory. - CO-co11-h01: Uses `payments` directory for team assignment. CAUTIONS: Ensure the path is correctly split and conditions are evaluated in order. Avoid assuming unknown team mappings.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.