# Hotel Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Check condition a**: Determine if the first meeting is strictly before 09:00 on the day after check-in. In this case, the meeting is at 14:00, so condition a is false.
2. **Check condition b**: Verify if the lead guest's final intercity leg is a train. The trip involves a flight, so condition b is false.
3. **Check condition c**: Confirm if the booking covers at least three consecutive nights. The trip is for one night, making condition c false.
4. **Apply default**: Since all conditions (a-c) are false, select the default option (Qinglan Hotel).

## Retrieved Lessons
- **condition-priority-hotel-assignment**: Conditions must be evaluated in fixed priority order (a → b → c). The default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false.

## Execution Checklist
- **Verify meeting time**: Confirm the first meeting is at 14:00 (after 09:00), so condition a is false.
- **Analyze intercity transport**: The lead guest's route includes a flight, making condition b false.
- **Check stay duration**: The booking covers one night, so condition c is false.
- **Apply default**: Select Qinglan Hotel as the default when all conditions (a-c) are false.

## Cautions
- Ensure strict adherence to condition evaluation order (a → b → c).
- Verify local arrival times against 22:00 cutoff for condition d when applicable, but note that condition d is not part of the priority sequence.
- The default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false.

Current observations and environment feedback always override this skill.