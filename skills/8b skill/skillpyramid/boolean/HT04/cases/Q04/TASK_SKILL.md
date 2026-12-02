# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if the first meeting occurs strictly before 09:00 on the day after check-in. If true, select the hotel mapped to condition a.
2. **Evaluate condition b**: Verify if the lead guest's final intercity leg is a train. If true, select the hotel mapped to condition b.
3. **Evaluate condition c**: Confirm if the booking covers at least three consecutive nights. If true, select the hotel mapped to condition c.
4. **Default**: If all conditions a, b, and c are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition b (train arrival)**: When condition b is true and the lead guest has visited the city before (e = false), the correct hotel is not Hechuan Hotel. This is inferred from feedback that ruled out Hechuan in this scenario.
- **Default (Qinglan Hotel)**: When conditions a, b, and c are false, Qinglan Hotel is selected. This applies when the trip involves a flight (b = false), a single night (c = false), and a meeting at 14:00 (a = false).

## Execution Checklist
- **Check condition a**: The first meeting is at 14:00 (after 09:00), so condition a is false.
- **Check condition b**: The lead guest arrives via a high-speed train, so condition b is true. Rule out Hechuan Hotel based on feedback.
- **Check condition c**: The booking covers one night, so condition c is false.
- **Select hotel for condition b**: Since condition b is true and Hechuan Hotel is ruled out, choose between Yunbo, Qinglan, or Songting Hotel. Based on historical feedback and the default mapping, Qinglan Hotel is the safest choice when conditions a, b, and c are not all false.

## Cautions
- **Condition b mapping**: The exact hotel for condition b is not explicitly defined in all cases. Rely on feedback to rule out invalid options (e.g., Hechuan Hotel).
- **Default fallback**: Use Qinglan Hotel only when all conditions a, b, and c are false. In this scenario, condition b is true, so the default is not applied.
- **Feedback dependency**: Historical submissions may rule out specific hotels (e.g., Yunbo Hotel), reinforcing the need to prioritize verified mappings.

Current observations and environment feedback always override this skill.