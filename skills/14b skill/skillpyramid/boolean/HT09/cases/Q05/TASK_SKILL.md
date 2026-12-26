# Evaluate Hotel Selection Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on a sequence of logical conditions derived from the trip itinerary.

## Possible Strategies
1. Evaluate conditions in the strict order [a, e AND d, b, c, default]
2. Map the first true condition to its corresponding hotel using company policy
3. Use retrieved skills to verify condition truth values and hotel mappings

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel-selection**: Provides the general approach to evaluating conditions in sequence
- **HT-ht09-h20**: Shows how condition d (arrival after 22:00) maps to Hechuan Hotel
- **HT-ht09-h12**: Demonstrates how train arrival (b) and first visit (e) together map to Yunbo Hotel
- **HT-ht09-h01**: Provides explicit condition-to-hotel mappings for a, b, e AND d

## Execution Checklist
1. Confirm the lead guest's arrival time (21:59) makes condition d false
2. Verify the meeting starts at 08:59 (a = true)
3. Check if the first true condition is a (meeting before 09:00)
4. Map condition a to Hechuan Hotel based on HT-ht09-h01's rule
5. Confirm no earlier conditions (e AND d, b) are true
6. Select Hechuan Hotel as the result

## Cautions
- Must evaluate conditions in the exact order [a, e AND d, b, c, default]
- Hotel mappings depend on company policy not explicitly stated in the task
- Conflicting mappings between retrieved skills require prioritization based on context (e.g., HT-ht09-h01 applies to group travel)
- Default hotel (Songting) only applies if all conditions fail

Current observations and environment feedback always override this skill.