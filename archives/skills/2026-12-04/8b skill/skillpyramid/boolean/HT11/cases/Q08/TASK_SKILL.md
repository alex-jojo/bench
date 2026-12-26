# Hotel Selection with Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct hotel based on the company's travel policy by evaluating conditions a > b > c > d > e > f in order, using the first true condition to determine the selection.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00) first. Since the meeting is at 14:00, this is false.
2. Check condition b (train intercity leg). The lead guest arrives via high-speed train, making this true.
3. Confirm condition c (three consecutive nights) is false as the trip covers only one night.
4. Select Hechuan Hotel as the mapped option for condition b = true.

## Retrieved Lessons
- When condition b = true (train arrival), Hechuan Hotel is the selected option (train-arrival-hotel-selection, ht-ht11-h06).
- Conditions must be evaluated in strict priority order (a > b > c > d > e > f) (condition-evaluation-logic).

## Execution Checklist
- Verify meeting time (14:00) confirms condition a is false.
- Confirm intercity transport type (high-speed train) makes condition b = true.
- Check stay duration (1 night) confirms condition c is false.
- Since condition b is true and evaluated before other conditions, select Hechuan Hotel.

## Cautions
- Do not override condition priority order even if multiple conditions are true.
- Ensure accurate identification of intercity transport type (train vs. non-train).
- The arrival time (20:40) is irrelevant here since condition b already applies.

Current observations and environment feedback always override this skill.