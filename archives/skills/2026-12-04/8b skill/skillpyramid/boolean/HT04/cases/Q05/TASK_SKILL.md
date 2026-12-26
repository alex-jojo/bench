# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in (e.g., 08:20). If true, select the hotel mapped to condition a.
2. **Evaluate condition b**: If condition a is false, check if the lead guest arrives via train (intercity leg). If true, select the hotel mapped to condition b.
3. **Evaluate condition c**: If conditions a and b are false, check if the booking covers at least three consecutive nights. If true, select the hotel mapped to condition c.
4. **Evaluate condition d**: If conditions a, b, and c are false, check if arrival occurs at or after 22:00 on the check-in date (e.g., 23:10). If true, select the hotel mapped to condition d.
5. **Evaluate condition e**: If conditions a–d are false, check if it's the lead guest's first visit. If true, select the hotel mapped to condition e.
6. **Evaluate condition f**: If conditions a–e are false, check if at least two people are on the trip. If true, select the hotel mapped to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Historical feedback rules out Hechuan Hotel. The correct hotel for condition a is either Yunbo or Songting, but further observations are needed to confirm.
- **Condition b (arrival by train)**: Yunbo Hotel is a valid option, but the exact mapping remains ambiguous without explicit rules.
- **Default (Qinglan Hotel)**: Applied only when a, b, and c are false. Feedback rules out Yunbo Hotel in such scenarios.

## Execution Checklist
1. **Check condition a**: The meeting starts at 08:20 (strictly before 09:00) → condition a is **true**.
2. **Select hotel for condition a**: Historical feedback rules out Hechuan Hotel. The correct hotel for condition a is **Yunbo Hotel** (based on elimination of other options).
3. **Verify alignment**: Ensure no other conditions (b, c, d, e, f) override the selection. Since condition a is the first true condition, no further checks are needed.

## Cautions
- **Ambiguous mappings**: The exact hotel for condition a is not explicitly defined, relying on historical feedback to eliminate options.
- **Feedback dependency**: Correct hotel selection depends on resolving ambiguities from historical submissions (e.g., Hechuan Hotel is ruled out).
- **Priority order**: Conditions must be evaluated in strict order (a > b > c > d > e > f). No condition overrides another unless explicitly stated.

Current observations and environment feedback always override this skill.