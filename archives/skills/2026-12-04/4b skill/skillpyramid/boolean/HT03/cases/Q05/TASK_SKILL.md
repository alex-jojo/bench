# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the lead guest's travel method, meeting timing, and booking conditions.

## Possible Strategies
1. **Check Condition a**: If the meeting starts before 09:00 on the day after check-in, select Songting Hotel.
2. **Check Condition b**: If the lead guest arrives by train, delegate to the train-arrival-hotel-selection skill (Hechuan Hotel).
3. **Check Condition c**: If the booking covers at least three consecutive nights, select Hechuan Hotel.
4. **Default**: If none of the above, select the default hotel based on remaining conditions.

## Retrieved Lessons
- **HT-ht03-h15**: Select Songting Hotel when a meeting starts before 09:00.
- **train-arrival-hotel-selection**: Select Hechuan Hotel when arriving by train.
- **HT-ht03-h01**: Delegate to train-arrival-hotel-selection for train-based travel.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.
   - If true: Select Songting Hotel.
2. **Check Condition b**: Lead guest arrives by train.
   - If true: Delegate to train-arrival-hotel-selection (Hechuan Hotel).
3. **Check Condition c**: Booking covers at least three consecutive nights.
   - If true: Select Hechuan Hotel.
4. **Default**: If none of the above, select the default hotel based on remaining conditions.

## Cautions
- Conditions must be evaluated in strict order. Prioritize condition a over b and c if applicable.
- Ensure the lead guest's arrival method and meeting timing are correctly assessed.
- Current observations and environment feedback always override this skill.