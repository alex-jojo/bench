# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a-f in sequence and applying the first true condition's corresponding hotel. If all conditions are false, use the default hotel.

## Possible Strategies
1. **Check Condition a**: If the meeting starts strictly before 09:00 on the day after check-in, select **Songting Hotel**.
2. **Check Condition b**: If the lead guest arrives by train, select **Qinglan Hotel**.
3. **Check Condition c**: If the booking covers three consecutive nights, select **Hechuan Hotel**.
4. **Check Condition d**: If arrival is at or after 22:00 on the check-in date, consider this but defer to earlier conditions.
5. **Check Condition e**: If the lead guest is visiting for the first time, select **Hechuan Hotel**.
6. **Check Condition f**: If multiple travelers are present, defer to earlier conditions.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Excludes **Songting Hotel** due to feedback (HT-ht08-h04).
- **Condition b (train arrival)**: Selects **Qinglan Hotel** (HT-ht08-h01).
- **Condition c (three consecutive nights)**: Selects **Hechuan Hotel** (HT-ht08-h07).
- **Default**: Falls back to **Yunbo Hotel** if all conditions are false.

## Execution Checklist
1. **Verify Trip Details**:
   - Confirm 2 travelers (condition f = true).
   - Check lead guest's prior visit (condition e = false).
   - Confirm arrival by intercity coach (condition b = false).
   - Confirm 3-night booking (condition c = true).
   - Confirm arrival at 22:00 (condition d = true).
   - Confirm meeting starts at 09:00 (condition a = false).

2. **Evaluate Conditions in Order**:
   - **Condition a**: False (meeting at 09:00).
   - **Condition b**: False (coach arrival).
   - **Condition c**: True (3 consecutive nights).

3. **Select Hotel Based on First True Condition**:
   - Since **condition c** is true, select **Hechuan Hotel**.

## Cautions
- **Condition c** takes precedence over **condition d** due to evaluation order.
- **Songting Hotel** is excluded for **condition a** based on feedback.
- Ensure **Hechuan Hotel** is selected for **condition c**, as it aligns with the three-night booking requirement.
- If all conditions are false, default to **Yunbo Hotel**.

Current observations and environment feedback always override this skill.