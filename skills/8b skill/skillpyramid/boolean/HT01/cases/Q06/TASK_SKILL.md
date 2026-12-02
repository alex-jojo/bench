# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct hotel based on the company's travel policy by evaluating conditions a, b, c, and using the default when necessary.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 (condition a).
2. Verify if the lead guest's final intercity leg is a train (condition b).
3. Confirm the booking covers at least three consecutive nights (condition c).
4. If all conditions are false, apply the default selection based on arrival time and first visit status.

## Retrieved Lessons
- When condition a (meeting before 09:00) is true, Songting Hotel is selected (HT-ht01-h10).
- When condition b (train arrival) is true, Qinglan Hotel is selected (HT-ht01-h09).
- When condition c (3+ consecutive nights) is true, the default selection is applied.
- The default selection considers arrival time (d) and first visit (e) if conditions a, b, and c are false.

## Execution Checklist
1. **Check condition a**: The meeting starts at 09:00, which is not strictly before 09:00 → **false**.
2. **Check condition b**: The lead guest arrived by intercity coach (not train) → **false**.
3. **Check condition c**: The booking covers 3 consecutive nights → **true**.
4. **Apply condition c logic**: Since condition c is true, use the default selection.
5. **Default selection**: Evaluate arrival time (22:00 on check-in date) and first visit (true). The default maps to **Qinglan Hotel** based on priority rules and feedback patterns.

## Cautions
- Conditions a and b are prioritized over others.
- The default selection depends on arrival time (d) and first visit (e).
- Ensure no other conditions override the default when c is true.
- Verify that the default aligns with the company's travel policy for arrival time and first visits.

Current observations and environment feedback always override this skill.