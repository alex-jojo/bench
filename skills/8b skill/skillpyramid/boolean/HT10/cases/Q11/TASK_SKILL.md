# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions, prioritizing condition evaluation order (a → b → c) and incorporating overrides for specific scenarios.

## Possible Strategies
1. Evaluate conditions in order: a (early meeting), b (train arrival), c (three consecutive nights)
2. Use the first true condition to determine the hotel:
   - If condition a is true: 
     - Select **Yunbo Hotel** if the lead guest arrived by train (b = true)
     - Select **Hechuan Hotel** if the lead guest did not arrive by train (b = false)
   - If condition b is true: Select **Yunbo Hotel**
   - If condition c is true: Select **Qinglan Hotel**
3. Apply overrides for first-time visitors arriving after 22:00 (d = true) and first visit (e = true) when conditions a/b/c are false

## Retrieved Lessons
- **Condition a priority**: When a meeting starts before 09:00 (a = true), prioritize this condition over b and c. If the lead guest arrived by train (b = true), select **Yunbo Hotel**.
- **Train arrival override**: When the lead guest arrives by train (b = true) and conditions a/c are false, select **Yunbo Hotel**.
- **Three-night stay**: For trips with at least three consecutive nights (c = true), select **Qinglan Hotel**.
- **First-time visitor override**: For first-time visitors arriving after 22:00 (d = true) and e = true, select **Hechuan Hotel** if conditions a/b/c are false.

## Execution Checklist
1. Check if the first meeting starts before 09:00 (a = true):
   - If yes, check if the lead guest arrived by train (b = true):
     - If yes → Select **Yunbo Hotel**
     - If no → Select **Hechuan Hotel**
2. If a is false, check if the lead guest arrived by train (b = true):
   - If yes → Select **Yunbo Hotel**
3. If b is false, check if the booking covers at least three consecutive nights (c = true):
   - If yes → Select **Qinglan Hotel**
4. If a/b/c are all false, check if the lead guest is a first-time visitor arriving after 22:00 (d = true and e = true):
   - If yes → Select **Hechuan Hotel**
   - If no → Use default selection (typically **Songting Hotel**)

## Cautions
- Prioritize condition evaluation order (a > b > c) strictly
- Avoid selecting **Hechuan Hotel** when condition b (train arrival) is true
- Ensure overrides for d = true and e = true are only applied when a/b/c are false
- Verify the lead guest's intercity arrival method (train vs. other) for condition b
- Confirm the meeting time is strictly before 09:00 for condition a
- Check the stay duration for condition c (minimum 3 consecutive nights)

Current observations and environment feedback always override this skill.