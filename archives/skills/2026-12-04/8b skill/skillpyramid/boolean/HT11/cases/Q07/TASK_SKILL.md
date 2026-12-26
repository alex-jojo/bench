# Hotel Selection by Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the lead guest's train arrival and trip conditions using a structured evaluation framework. Prioritizes train arrival (condition `b = true`) when applicable.

## Possible Strategies
1. Verify the lead guest's intercity transport type (train) to confirm condition `b = true`
2. Check meeting timing (condition `a`) to ensure it's false (meeting starts at 09:30)
3. Confirm stay duration (condition `c`) is false (one night stay)
4. Evaluate arrival time (condition `d`) to confirm it's false (arrival at 19:30)
5. Determine first visit status (condition `e`) is false (lead guest has visited before)
6. Check group size (condition `f`) to confirm it's false (only one traveler)

## Retrieved Lessons
- When condition `b = true` (train intercity leg) and no higher-priority conditions (a-f) override, select **Hechuan Hotel**
- Condition evaluation follows strict priority order: `a > b > c > d > e > f`
- Train arrival (condition `b`) takes precedence when true and no earlier conditions are met

## Execution Checklist
- Confirm intercity transport is a high-speed train (condition `b = true`)
- Verify meeting starts at 09:30 (condition `a = false`)
- Confirm stay duration is one night (condition `c = false`)
- Check arrival time is 19:30 (condition `d = false`)
- Note lead guest has visited before (condition `e = false`)
- Confirm only one traveler (condition `f = false`)
- Select **Hechuan Hotel** as it's the mapped option for condition `b = true`

## Cautions
- Assumes train arrival (b=true) when intercity leg is train
- Does not override other conditions if they become true
- Requires accurate identification of intercity transport type (train vs. non-train)
- Ensures no higher-priority conditions (a-f) are met before applying condition `b`

Current observations and environment feedback always override this skill.