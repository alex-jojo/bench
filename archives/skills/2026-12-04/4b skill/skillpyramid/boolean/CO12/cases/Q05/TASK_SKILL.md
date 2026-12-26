# codeowner-determination-by-path

## Purpose
Determines the team ownership for a file path based on directory structure and naming conventions. TASK_CLASS: CODEOWNERS_RESOLUTION HIGH_LEVEL_LOGIC: Evaluate path components against predefined rules to identify the team. Check conditions in order: if the path starts with sdk/tests/, use that rule. Otherwise, check for directory components like v2, models, or generated. SUBGOALS: Check if path starts with sdk/tests/, check for directory components (v2, models, generated), and default to core if none apply. SUCCESS_CRITERIA: Assign the correct team label based on the first matching condition. RETRIEVED_LESSONS_TO_INTEGRATE: CO-co12-h20 (sdk/tests/ paths), CO-co12-h17 (test files), CO-co12-h06 (directory components). CAUTIONS: Ensure conditions are evaluated in order. Prioritize sdk/tests/ paths over other components.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.