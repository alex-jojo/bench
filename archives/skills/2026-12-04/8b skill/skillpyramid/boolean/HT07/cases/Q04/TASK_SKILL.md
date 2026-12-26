# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions in a strict priority order (a > b > c > d > e > f) based on the trip itinerary data.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (train arrival), c (stay duration), d (arrival time), e (first visit), f (group size).
2. Map the first true condition to the corresponding hotel using predefined rules.
3. Default to Qinglan Hotel if all conditions are false.

## Retrieved Lessons
- **Condition b (train arrival)** is true when the lead guest arrives via train (high-speed or conventional passenger train).
- **Condition a (meeting time)** is false if the meeting starts at 09:30, which is after 09:00.
- **Condition c (stay duration)** is false for a one-night stay.
- **Condition d (arrival time)** is false for arrival at 19:30, which is before 22:00.
- **Condition e (first visit)** is false since the lead guest has visited the city before.
- **Condition f (group size)** is false as only the lead guest is traveling.

## Execution Checklist
1. **Check condition a**: The meeting starts at 09:30, which is after 09:00 → **false**.
2. **Check condition b**: The lead guest arrives via high-speed train → **true**.
3. **Check condition c**: The stay is for one night → **false**.
4. **Check condition d**: Arrival at 19:30 is before 22:00 → **false**.
5. **Check condition e**: Lead guest has visited the city before → **false**.
6. **Check condition f**: Only one person is traveling → **false**.
7. **Map the first true condition (b)**: Select **Songting Hotel** when condition b is true and is the first true condition.

## Cautions
- Ensure accurate interpretation of time thresholds (e.g., 22:00 cutoff for arrival time).
- Verify travel mode (train vs. flight/bus/car) for condition b.
- The default (Qinglan Hotel) only applies if all conditions are false, which is not the case here.

Current observations and environment feedback always override this skill.