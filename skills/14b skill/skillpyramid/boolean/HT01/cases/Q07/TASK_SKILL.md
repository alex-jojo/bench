# Hotel Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate conditions a-f in sequence to determine the hotel, using the first true condition or default if all are false

## Possible Strategies
1. Evaluate conditions in strict order (a → f)
2. For each condition:
   - Check if it is true based on trip data
   - If true, select the hotel associated with that condition
   - Stop evaluation after the first true condition
3. If all conditions are false:
   - Apply the predefined default hotel selection

## Retrieved Lessons
- **hotel-selection-protocol**: Evaluates conditions in sequence, with the first true condition determining the hotel choice.
- **HT-abstract-hotel-selection**: Abstract framework for sequential condition evaluation.
- **HT-ht01-h03**: Provisional skill indicating that when conditions b AND c are true, Hechuan Hotel should be avoided.
- **HT-ht01-h05**: If conditions a AND f are true, Qinglan Hotel is selected.
- **HT-ht01-h10**: When conditions b AND d are true, Hechuan Hotel is selected.

## Execution Checklist
1. **Evaluate Condition a**: Meeting starts before 09:00 on the morning after check-in.
   - In this case, the meeting starts at 08:59, so **a is true**.
2. **Check if Condition a applies**: If true, select the hotel associated with condition a.
   - Based on HT-ht01-h05, if a AND f are true, Qinglan Hotel is selected. However, in this case, f is false (only one traveler), so the condition a alone may map to a different hotel.
3. **If Condition a is false**, proceed to evaluate condition c (booking covers at least three consecutive nights).
   - Here, c is true (3 consecutive nights), but since a is already true, this step is skipped.
4. **If Condition c is false**, evaluate condition d (arrival at or after 22:00 on check-in date).
   - Here, d is false (arrival at 21:59).
5. **If all conditions a, c, and d are false**, apply the default hotel selection.
   - In this case, a is true, so the default is not used.

## Cautions
- Conditions must be evaluated in strict order (a → f).
- The mapping between conditions and hotels is not explicitly defined in the task description and must be inferred from historical submissions.
- Environment feedback may override the default logic if new information is provided.

Current observations and environment feedback always override this skill.