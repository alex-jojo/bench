# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting before 09:00), b (train arrival), and d (arrival after 22:00) in order. If all are false, use the default option.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 on the day after check-in (condition a).
2. Verify if the lead guest's intercity leg is a train (condition b).
3. Confirm if arrival time is at or after 22:00 on the check-in date (condition d).
4. Use the default option if all conditions are false.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: If true, select **Hechuan Hotel** (condition-a-hechuan-hotel).
- **Condition b (train arrival)**: If true, select **Yunbo Hotel** (condition-b-yunbo-hotel).
- **Condition d (arrival after 22:00)**: If true, select **Yunbo Hotel** (HT-ht03-h11).
- **Default**: If all conditions are false, use the default option (Qinglan Hotel).

## Execution Checklist
1. **Check condition a**: 
   - The meeting starts at 08:30, which is strictly before 09:00. **Condition a is true**.
   - Select **Hechuan Hotel** based on condition-a-hechuan-hotel.
2. **Check condition b**: 
   - The lead guest's intercity leg is a high-speed train. **Condition b is true**.
   - However, condition a is already true, so condition b is not evaluated further.
3. **Check condition d**: 
   - Arrival time is 23:00, which is after 22:00. **Condition d is true**.
   - But condition a is evaluated first, so condition d is not considered.
4. **Default**: 
   - All conditions are false, so use the default option (Qinglan Hotel).

## Cautions
- Conflicting condition mappings may exist; prioritize condition evaluation order.
- Ensure arrival time calculations consider local time zones.
- If condition a is true, it overrides other conditions regardless of their truth value.

Current observations and environment feedback always override this skill.