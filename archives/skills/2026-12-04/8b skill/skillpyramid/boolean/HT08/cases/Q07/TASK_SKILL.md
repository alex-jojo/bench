# Hotel Selector for Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines the correct hotel when condition `b` (train arrival) is true, prioritizing this condition over others in the evaluation sequence. Excludes Songting Hotel when applicable.

## Possible Strategies
1. Verify arrival method (train) for condition `b`.
2. Confirm meeting time (after 09:00) for condition `a`.
3. Check stay duration (one night) for condition `c`.
4. If condition `b` is true, select Hechuan Hotel as the required hotel.
5. Exclude Songting Hotel when condition `b` is true.

## Retrieved Lessons
- **HT-ht08-h01**: Exclude "Songting Hotel" when condition `b` is true.
- **HT-ht08-h13**: Select Hechuan Hotel when condition `b` is true, delegating condition `a` prioritization to the shared atomic skill.
- **condition-a-hotel-selector**: Prioritize condition `a` if true, but defer to condition `b` when applicable.

## Execution Checklist
- **Verify arrival method**: Confirm lead guest's final intercity leg is a train (high-speed train in this case).
- **Check meeting time**: Confirm first meeting is at 14:00 (after 09:00), making condition `a` false.
- **Evaluate stay duration**: Confirm the trip covers one night, making condition `c` false.
- **Apply condition `b` priority**: Since `b` is true and evaluated before `a` or `c`, select Hechuan Hotel.
- **Exclude Songting Hotel**: Ensure Songting is not selected when condition `b` is true.

## Cautions
- Assumes train arrival method; verify this explicitly in the observation.
- Requires confirmation that condition `a` is false (meeting after 09:00).
- Stay duration must be confirmed as one night to invalidate condition `c`.
- Default hotel (Hechuan) is only used when all conditions are false, but condition `b` being true overrides this.

Current observations and environment feedback always override this skill.