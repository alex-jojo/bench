# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the evaluation of conditions a, b, c in order, with a default fallback if all are false. Excludes Songting Hotel when condition b (train arrival) is true.

## Possible Strategies
1. Evaluate conditions in order: a → b → c.
2. If condition a (meeting before 09:00) is true, use the shared condition-a-hotel-selector.
3. If condition b (train arrival) is true, exclude Songting Hotel and select Hechuan Hotel.
4. If condition c (three consecutive nights) is true, apply its logic.
5. If all conditions are false, use the default hotel (Hechuan).

## Retrieved Lessons
- When condition **b** (train arrival) is true, **Songting Hotel** is excluded, and **Hechuan Hotel** is selected as the primary choice.
- Condition **a** (meeting before 09:00) takes priority over **b** if true.
- The default hotel (Hechuan) is used only if all conditions are false.

## Execution Checklist
- **Check condition a**: Is the meeting on the day after check-in before 09:00? (Answer: No, meeting is at 14:00)
- **Check condition b**: Is the lead guest's final intercity leg a train? (Answer: Yes, high-speed train)
- **Check condition c**: Does the booking cover three consecutive nights? (Answer: No, one night)
- **Apply condition b logic**: Exclude Songting Hotel and select Hechuan Hotel as the required hotel.

## Cautions
- Ensure condition b's train arrival status is correctly identified.
- Verify arrival time (20:40) is before 22:00, so condition d is false.
- Do not select Songting Hotel when condition b is true.
- The default hotel (Hechuan) is only used if all conditions are false, which is not the case here.

Current observations and environment feedback always override this skill.