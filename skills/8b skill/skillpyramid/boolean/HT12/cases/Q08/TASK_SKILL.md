# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Evaluate conditions in strict priority order**: 
   - **Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting starts at 09:00, so condition a is **false**.
   - **Condition b**: Verify if the lead guest's intercity leg is a train. The lead guest arrived by a conventional passenger train, so condition b is **true**.
   - **Condition c**: Confirm if the booking covers at least three consecutive nights. The booking is for 3 consecutive nights, so condition c is **true**.
2. **Select the hotel associated with the first true condition**: 
   - Since condition b is true (train arrival), the hotel mapped to condition b is selected. Based on the task structure, this corresponds to **Yunbo Hotel**.
3. **Default fallback**: If all conditions (a-c) are false, use **Qinglan Hotel** as the default.

## Retrieved Lessons
- **condition-priority-hotel-assignment**: Use a → b → c priority order with Qinglan Hotel as default. Condition b (train arrival) maps to Yunbo Hotel in this scenario.

## Execution Checklist
- **Check meeting time**: Confirm the first meeting starts at 09:00 (condition a is false).
- **Verify arrival method**: Ensure the lead guest arrived by train (condition b is true).
- **Confirm stay duration**: Validate the booking covers 3 consecutive nights (condition c is true).
- **Select hotel for condition b**: Choose Yunbo Hotel as it aligns with the train arrival condition.

## Cautions
- Assumes condition-to-hotel mapping exists (e.g., condition b → Yunbo Hotel).
- Requires accurate condition evaluation to avoid incorrect selections.
- Feedback may rule out specific mappings (e.g., Songting Hotel for condition a), so adapt based on historical submissions.

Current observations and environment feedback always override this skill.