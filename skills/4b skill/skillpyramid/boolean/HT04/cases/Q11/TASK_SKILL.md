# hotel-selection-based-on-conditions

## Purpose
Selects the appropriate hotel based on the first true condition from a prioritized set of criteria related to the trip itinerary and company policy. TASK_CLASS: Condition-based Decision Making HIGH_LEVEL_LOGIC: Evaluate the six facts (a-f) in order of priority to determine the hotel. The first true condition dictates the selection; if none are true, the default is used. SUBGOALS: 1. Check if condition a (meeting starts before 09:00) is true. 2. If a is false, check condition b (train arrival). 3. If b is false, check condition c (three nights stay). 4. If c is false, check condition d (arrival after 22:00). 5. If d is false, check condition e (first visit). 6. If e is false, check condition f (at least two people). SUCCESS_CRITERIA: The hotel is selected based on the first true condition or the default if none apply. RETRIEVED_LESSONS_TO_INTEGRATE: - HT-ht04-h03: Train arrival triggers condition b. - HT-ht04-h07: Condition a (meeting time) triggers specific hotel logic. - condition-evaluation-hotel-selection: Evaluates conditions in sequence. CAUTIONS: Ensure conditions are evaluated in the specified order. Verify arrival times and meeting schedules against the cutoff times.

## Workflow
1. Clarify the user's goal and required inputs.
2. Reuse any referenced skill exactly at the step where it fully covers a subtask.
3. Fill gaps with task-specific reasoning while preserving the retrieved collection's writing style.
4. Verify that the final output satisfies the user's query and does not depend on unstated files.