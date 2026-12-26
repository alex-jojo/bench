# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on prioritized conditions (a > b > c > d > e > f) and company travel policies, defaulting to Qinglan Hotel when no conditions apply.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 (e.g., 08:30). If true, select a hotel mapped to condition a (Yunbo Hotel, as Songting and Hechuan were ruled out in historical feedback).
2. **Evaluate condition b**: Confirm arrival via train (high-speed train in this case). If true, consider hotels mapped to train arrivals (Yunbo, Qinglan, Songting, Hechuan).
3. **Evaluate condition c**: Verify 3 consecutive nights. If true, prioritize hotels mapped to multi-night stays (Hechuan, Songting, Qinglan).
4. **Default**: If all conditions a–c are false, select Qinglan Hotel. However, in this case, condition a is true, so the default is not used.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Historical feedback rules out Songting Hotel. Hechuan Hotel was also incorrect in similar scenarios, leaving Yunbo Hotel as the likely candidate.
- **Condition b (train arrival)**: High-speed train arrivals map to Yunbo, Qinglan, Songting, or Hechuan, but condition a takes precedence.
- **Condition c (3 consecutive nights)**: Validates the stay duration but is secondary to condition a.
- **Default (Qinglan Hotel)**: Only applies if a, b, and c are false, which is not the case here.

## Execution Checklist
- **Check meeting time**: Confirm the first meeting starts at 08:30 (condition a = true).
- **Verify arrival method**: High-speed train (condition b = true).
- **Confirm stay duration**: 3 consecutive nights (condition c = true).
- **Apply priority rules**: Condition a is the first true condition, so select the hotel mapped to a (Yunbo Hotel).
- **Avoid incorrect options**: Exclude Songting and Hechuan based on historical feedback.

## Cautions
- **Ambiguity in mappings**: Condition a’s hotel mapping relies on historical feedback, which may not cover all scenarios.
- **Prioritize condition order**: Always evaluate a > b > c > d > e > f strictly.
- **Update defaults**: If conditions e (first visit) or f (group size) affect the selection, re-evaluate the priority order.

Current observations and environment feedback always override this skill.