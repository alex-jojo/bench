# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: If a meeting starts strictly before 09:00 on the day after check-in (e.g., 08:30), select a hotel mapped to condition a (Yunbo Hotel, based on feedback ruling out Hechuan and Songting).
2. **Evaluate condition b**: If the lead guest arrives via train (intercity leg), select a hotel mapped to condition b (Yunbo Hotel, as per condition-driven-hotel-selector).
3. **Evaluate condition c**: If the booking covers at least three consecutive nights, select a hotel mapped to condition c (Hechuan Hotel, but feedback rules this out).
4. **Evaluate condition d**: If arrival occurs at or after 22:00 on the check-in date (e.g., 23:00), select a hotel mapped to condition d (Qinglan Hotel, as per HT-ht04-h11).
5. **Evaluate condition e**: If it's the lead guest's first visit, select a hotel mapped to condition e (Yunbo Hotel, per condition-driven-hotel-selector).
6. **Evaluate condition f**: If at least two people are on the trip, select a hotel mapped to condition f (Hechuan Hotel, but feedback rules this out).
7. **Default**: If all conditions fail, select Qinglan Hotel (default option).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Feedback rules out Hechuan Hotel and Songting Hotel, leaving Yunbo Hotel as the likely candidate.
- **Condition b (arrival by train)**: Yunbo Hotel is a mapped option, but condition a takes precedence.
- **Condition d (arrival at 22:00+)**: Qinglan Hotel is a mapped option, but condition a is evaluated first.
- **Default**: Qinglan Hotel is the fallback, but only when all conditions (a, b, c) are false.

## Execution Checklist
1. **Check condition a**: Meeting at 08:30 → true. Select Yunbo Hotel (based on feedback ruling out other options).
2. **Check condition b**: Train arrival → true, but a is already true.
3. **Check condition c**: 3 nights → true, but a is already true.
4. **Check condition d**: Arrival at 23:00 → true, but a is already true.
5. **Check condition e**: First visit → true, but a is already true.
6. **Check condition f**: Two people → true, but a is already true.
7. **Default**: Not needed since a is true.

## Cautions
- **Ambiguity in mappings**: Condition a's exact hotel mapping is inferred from feedback, which may not be fully confirmed.
- **Feedback reliance**: Historical feedback rules out certain hotels for specific conditions, but further observations may refine this.
- **Priority order**: Always evaluate conditions in order (a > b > c > d > e > f), even if multiple conditions are true.

Current observations and environment feedback always override this skill.