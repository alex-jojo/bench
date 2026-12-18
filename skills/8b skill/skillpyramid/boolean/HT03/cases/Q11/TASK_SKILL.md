# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions in order of priority: meeting timing (a), train arrival (b), and stay duration (c). If all conditions are false, use the default option.

## Possible Strategies
1. **Check Condition a**: If the first meeting starts strictly before 09:00 on the day after check-in, select Songting Hotel (confirmed by HT-ht03-h09).
2. **Check Condition b**: If the lead guest arrives via train (high-speed or conventional), prioritize Yunbo Hotel (per train-arrival-hotel-selector), but override if Condition a is true.
3. **Check Condition c**: If the booking covers at least three consecutive nights, select Hechuan Hotel (based on condition c).
4. **Default**: If all conditions are false, choose Qinglan Hotel.

## Retrieved Lessons
- **HT-ht03-h09**: When condition a (meeting before 09:00) is true, Songting Hotel is the correct choice. This aligns with the scenario's 08:30 meeting time.
- **train-arrival-hotel-selector**: Train arrival (condition b) typically maps to Yunbo Hotel, but this is overridden if condition a is true.
- **HT-ht03-h15**: When both a and b are true, Yunbo Hotel is invalid, reinforcing that condition a takes precedence.

## Execution Checklist
- **Check if condition a is true**: The meeting starts at 08:30, satisfying condition a. Select **Songting Hotel** immediately.
- **Verify arrival method (condition b)**: High-speed train arrival is noted, but condition a already determines the selection.
- **Confirm stay duration (condition c)**: The stay is for one night, so condition c is false.
- **Default option**: If no conditions are met, use Qinglan Hotel, but this is not required here.

## Cautions
- **Condition Priority**: Always evaluate condition a first. Even if condition b is true, it is secondary to a.
- **Feedback Validation**: Ensure that condition a's mapping to Songting Hotel is consistent with historical feedback (e.g., HT-ht03-h09).
- **Avoid Conflicts**: Do not assume condition b overrides a unless a is explicitly false.

Current observations and environment feedback always override this skill.