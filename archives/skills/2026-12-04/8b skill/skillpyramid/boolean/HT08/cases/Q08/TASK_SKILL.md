# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions.

## Possible Strategies
1. Check if the first meeting is before 09:00 (condition a)
2. If not, check if the lead guest arrived by train (condition b)
3. If not, check if the booking covers three consecutive nights (condition c)
4. If none apply, use the default hotel option

## Retrieved Lessons
- When condition a is true (meeting before 09:00), select the hotel associated with this scenario
- When condition b is true (train arrival), use the train-specific hotel selection logic
- When condition c is true (three consecutive nights), apply the consecutive night selection criteria

## Execution Checklist
- Verify the meeting time is strictly before 09:00 (e.g., 08:20)
- Confirm the lead guest's arrival transport type (train in this case)
- Check if the booking duration meets three consecutive nights (5 nights here)
- If all conditions fail, default to the remaining hotel option

## Cautions
- Conditions must be evaluated in order: a → b → c
- Ensure accurate parsing of local arrival times and meeting schedules
- The lead guest's travel status (alone or with others) affects condition evaluation
- Arrival time comparisons must use 22:00 as the cutoff for condition d

Current observations and environment feedback always override this skill.