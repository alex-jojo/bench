# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy, using ordered condition checks and retrieved lessons.

## Possible Strategies
Evaluate conditions in the order of arrival time (d), train arrival (b), and first visit (e) using the shared condition evaluation framework. Apply hotel mappings from retrieved skills when conditions match.

## Retrieved Lessons
- HT-ht09-h09: Select Hechuan Hotel when lead guest arrives by train (b = true) and checks in after 22:00 (d = true)
- HT-ht09-h19: Select Yunbo Hotel for first-time visitors (e = true) if no earlier conditions apply
- evaluate-conditions-select-hotel: Evaluate conditions in order a → b → c → d → e → f

## Execution Checklist
1. Check if arrival time (d) is after 22:00 on check-in date (true for 00:20 next day)
2. Verify lead guest's arrival method is a train (b = true for high-speed train)
3. Confirm if (b AND d) is the first true condition in the evaluation sequence
4. Select **Hechuan Hotel** when (b AND d) is true
5. If (b AND d) is false, check if first visit (e) is true (false in this case)
6. If no conditions apply, use the default hotel from the task structure

## Cautions
- Arrival time must be strictly local time (00:20 is valid)
- Train classification excludes local transfers (metro is ignored)
- Group size (f = true) does not override condition evaluation order
- Default hotel selection is only used when all conditions are false

Current observations and environment feedback always override this skill.