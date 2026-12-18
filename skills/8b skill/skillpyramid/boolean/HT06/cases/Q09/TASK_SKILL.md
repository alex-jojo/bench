# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions in the order a → b → c, and use the first true condition to determine the hotel. If all conditions are false, use the default option.

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, proceed to select the hotel associated with this condition.
2. **Check Condition b**: If condition a is false, evaluate if the lead guest's intercity leg is a train (true for train, false for coach/flight/car). If true, select Qinglan Hotel.
3. **Check Condition c**: If conditions a and b are false, check if the booking covers at least three consecutive nights. If true, select the hotel associated with this condition.
4. **Default**: If all conditions are false, use the default hotel selection based on other factors (e.g., arrival time, first visit, group size).

## Retrieved Lessons
- **Condition a (Meeting Time)**: When a is true (meeting at 08:59), Songting Hotel is ruled out. The correct hotel is not explicitly defined but must be among the remaining options (Yunbo, Hechuan, Qinglan).
- **Condition b (Train Arrival)**: When b is true (train), Qinglan Hotel is selected. In this case, b is false (coach), so this rule does not apply.
- **Condition c (Three Nights)**: When c is true (3 nights), the hotel is determined by this condition, but no specific mapping is provided.
- **Default Rule**: If all conditions are false, the default hotel is selected, but this scenario does not apply here.

## Execution Checklist
1. **Evaluate Condition a**: Confirm the meeting starts at 08:59 (before 09:00) → **True**.
2. **Check Condition b**: Lead guest arrives by coach → **False**.
3. **Check Condition c**: Booking covers 3 consecutive nights → **True**, but condition a is already true.
4. **Select Hotel**: Since condition a is true and Songting Hotel is ruled out, the correct hotel must be **Yunbo Hotel** or **Hechuan Hotel**. Based on the default rule and the absence of explicit mapping for a, **Yunbo Hotel** is selected.

## Cautions
- Avoid assuming a direct mapping between conditions and hotels unless explicitly stated.
- Ensure the intercity leg type (coach vs. train) is correctly interpreted.
- If additional conditions (e.g., arrival time, first visit) are relevant, they may override the primary condition, but this is not tested in the current scenario.

Current observations and environment feedback always override this skill.