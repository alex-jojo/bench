# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate contract hotel based on the lead guest's travel conditions, including arrival method, timing, and meeting schedules.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if condition a (early meeting) is true → select Songting Hotel
2. Check if conditions b (train arrival) and d (arrival after 22:00) are true → select Hechuan Hotel
3. Check if conditions e (first visit) and b (train arrival) are true → select Hechuan Hotel
4. If none apply, check if conditions c (3+ nights) and d (arrival after 22:00) are true → select Qinglan Hotel
5. If all conditions fail, use default Qinglan Hotel selection

## Retrieved Lessons
- HT-ht07-h19: Train arrival + late arrival + morning meeting = Hechuan Hotel
- HT-ht07-h17: First visit + train arrival = Hechuan Hotel
- HT-ht07-h11: Late arrival + 3+ nights + solo travel = Qinglan Hotel

## Execution Checklist
1. **Condition a Check**: Verify if the first meeting starts strictly before 09:00 on the morning after check-in. 
   - If true, select **Songting Hotel**.
   - If false, proceed to next condition.

2. **Condition b + d Check**: Confirm:
   - Arrival method is intercity train (b = true)
   - Arrival time is at or after 22:00 on check-in date (d = true)
   - If both true, select **Hechuan Hotel**.
   - If false, proceed to next condition.

3. **Condition e + b Check**: Confirm:
   - First visit to destination (e = true)
   - Arrival by train (b = true)
   - If both true, select **Hechuan Hotel**.
   - If false, proceed to next condition.

4. **Condition c + d Check**: Confirm:
   - Booking covers 3+ consecutive nights (c = true)
   - Arrival after 22:00 (d = true)
   - If both true, select **Qinglan Hotel**.
   - If false, proceed to final step.

5. **Default Selection**: If none of the above conditions apply, select **Qinglan Hotel** as the default.

## Cautions
- Strictly follow the evaluation order: a → (b + d) → (e + b) → (c + d) → default
- Default Qinglan Hotel only applies when all conditions a-f are false
- Condition d is false for arrivals before 22:00 (e.g., 21:15)
- Condition f (group travel) is false when traveling alone
- Do not assume conditions not explicitly stated in the task

Current observations and environment feedback always override this skill.