# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on prioritized conditions (a > b > c > d > e > f) and apply specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in (e.g., 08:45). If true, select the hotel mapped to condition a.
2. **Evaluate condition b**: If the lead guest arrives via train (intercity leg), select the hotel mapped to condition b.
3. **Evaluate condition c**: If the booking covers at least three consecutive nights, select the hotel mapped to condition c.
4. **Evaluate condition d**: If arrival occurs at or after 22:00 on the check-in date (e.g., 00:20 next day), select the hotel mapped to condition d.
5. **Evaluate condition e**: If it's the lead guest's first visit, select the hotel mapped to condition e.
6. **Evaluate condition f**: If at least two people are on the trip, select the hotel mapped to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: True in this case (meeting at 08:45). Hotels mapped to a include Hechuan, Songting, or Yunbo. Historical feedback rules out Songting for similar scenarios.
- **Condition b (train arrival)**: False (flight arrival).
- **Condition c (three consecutive nights)**: False (one-night trip).
- **Condition d (arrival after 22:00)**: True (arrival at 00:20 next day), but condition a is evaluated first.
- **Condition e (first visit)**: False (lead guest has visited before).
- **Condition f (multiple travelers)**: False (only the lead guest is traveling).

## Execution Checklist
1. **Check condition a**: Confirm the meeting time (08:45) is strictly before 09:00. This is true.
2. **Select hotel for condition a**: Based on historical feedback, Songting Hotel is ruled out. The correct hotel for condition a is either Hechuan or Yunbo.
3. **Verify other conditions**: Since a is true, conditions b, c, d, e, and f are not evaluated.
4. **Default to Qinglan Hotel**: Only applicable if all conditions are false, which is not the case here.

## Cautions
- **Ambiguity in condition a mapping**: The exact hotel for condition a (Hechuan or Yunbo) requires further observations to confirm.
- **Priority of conditions**: Always evaluate conditions in order (a > b > c > d > e > f) and stop at the first true condition.
- **Feedback validation**: Historical feedback rules out certain hotels for specific condition combinations, reinforcing the need for prioritized evaluation.

Current observations and environment feedback always override this skill.