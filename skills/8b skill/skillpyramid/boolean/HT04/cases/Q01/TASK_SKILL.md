# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if a meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel linked to condition a.
2. **Evaluate condition b**: Check if the lead guest arrives via train (intercity leg). If true, select the hotel linked to condition b.
3. **Evaluate condition c**: Check if the booking covers at least three consecutive nights. If true, select the hotel linked to condition c.
4. **Evaluate condition d**: Check if arrival occurs at or after 22:00 on the check-in date. If true, select the hotel linked to condition d.
5. **Evaluate condition e**: Check if it's the lead guest's first visit. If true, select the hotel linked to condition e.
6. **Evaluate condition f**: Check if at least two people are on the trip. If true, select the hotel linked to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition b (train arrival)**: When true, the hotel selection includes Yunbo, Qinglan, Songting, or Hechuan. Historical feedback rules out Hechuan in some scenarios.
- **Default (Qinglan Hotel)**: Applied when conditions a, b, and c are all false. This aligns with instances where arrival is before 22:00, a single night, and no train arrival.

## Execution Checklist
- **Check condition a**: The first meeting is at 14:00 (after 09:00), so **a = false**.
- **Check condition b**: The lead guest arrives via high-speed train, so **b = true**.
- **Check condition c**: The trip covers one night, so **c = false**.
- **Check condition d**: Arrival is at 20:40 (before 22:00), so **d = false**.
- **Check condition e**: The lead guest has visited before, so **e = false**.
- **Check condition f**: Three travelers, so **f = true**.
- **First true condition**: **b = true** (train arrival). Select the hotel linked to condition b.
- **Hotel selection**: Based on condition b, the hotel could be Yunbo, Qinglan, Songting, or Hechuan. Historical feedback rules out Hechuan, so the default (Qinglan Hotel) is applied when conditions a, b, and c are false. However, since **b = true**, the hotel linked to condition b is selected. Given the ambiguity in mapping, the safest choice is **Qinglan Hotel**.

## Cautions
- **Ambiguity in condition-to-hotel mapping**: The exact hotel for condition b is not explicitly stated, requiring further observations.
- **Default assumption**: Qinglan Hotel is used only when all conditions a, b, and c are false. In this case, condition b is true, so the default is not applicable.
- **Feedback dependency**: Historical feedback rules out certain hotels (e.g., Hechuan) for specific conditions, reinforcing the need for prioritized evaluation.

Current observations and environment feedback always override this skill.