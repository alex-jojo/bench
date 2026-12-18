# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions and the lead guest's trip details.

## Possible Strategies
Evaluate conditions a, b, c, d, e, f in sequence using the condition-evaluation-process. The first true condition determines the hotel selection. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: False (meeting starts at 09:00).
- **Condition b (train arrival)**: False (arrived by intercity coach).
- **Condition c (three consecutive nights)**: True (booking spans 3 nights).
- **Condition d (arrival at or after 22:00)**: True (arrival at 22:00).
- **Condition e (first visit)**: False (lead guest has visited before).
- **Condition f (at least two people)**: True (2 travelers).

## Execution Checklist
1. **Check condition a**: False (meeting at 09:00).
2. **Check condition b**: False (coach arrival).
3. **Check condition c**: True (3 consecutive nights). Select **Hechuan Hotel** (mapped to condition c).
4. **Check condition d**: True (arrival at 22:00). If condition c is already true, skip.
5. **Check condition e**: False (not first visit).
6. **Check condition f**: True (2 people). Select **Qinglan Hotel** (mapped to condition f).

## Cautions
- Prioritize conditions in the order a → b → c → d → e → f.
- If multiple conditions are true, the first one in sequence determines the selection.
- Ensure the default hotel (e.g., Qinglan Hotel) is used only if all conditions are false.