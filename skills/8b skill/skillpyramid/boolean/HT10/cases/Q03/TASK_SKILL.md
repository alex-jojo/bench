# Hotel Selector Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (early meeting), b (train intercity leg), and c (three consecutive nights) in order. The first true condition determines the hotel selection. If all are false, use the default option.

## Possible Strategies
1. **Check Condition a**: If the meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59), prioritize this condition.
2. **Check Condition b**: If the lead guest's intercity leg is a train (true for trains, false for coach/flight/car), use this condition.
3. **Check Condition c**: If the booking covers at least three consecutive nights, use this condition.
4. **Default**: If all conditions a, b, c are false, use the default selection logic.

## Retrieved Lessons
- **Condition a (early meeting)**: If true, select **Hechuan Hotel** when the intercity leg is not a train (b = false). If the intercity leg is a train (b = true), select **Yunbo Hotel**.
- **Condition c (three consecutive nights)**: If true and condition a is false, select **Qinglan Hotel**.
- **Condition d (arrival after 22:00)**: If true and all prior conditions (a, b, c) are false, exclude **Hechuan Hotel**.
- **Condition e (first visit)**: Influences default logic when all conditions are false.
- **Condition f (multiple people)**: Influences default logic when all conditions are false.

## Execution Checklist
1. **Check Condition a**:
   - Is the meeting strictly before 09:00 on the day after check-in? (e.g., 08:59)
   - If yes, check the lead guest's intercity leg:
     - If the intercity leg is a **train** (b = true), select **Yunbo Hotel**.
     - If the intercity leg is a **coach** (b = false), select **Hechuan Hotel**.
2. **If Condition a is false, check Condition b**:
   - Is the lead guest's intercity leg a **train** (b = true)?
   - If yes, delegate to HT-ht10-h20 for **Songting Hotel**.
3. **If Condition b is false, check Condition c**:
   - Is the booking for **at least three consecutive nights** (c = true)?
   - If yes, select **Qinglan Hotel**.
4. **If all conditions a, b, c are false**:
   - Check if arrival is at or after **22:00** (d = true) and it's the **first visit** (e = true).
   - If both are true, exclude **Hechuan Hotel** and use default logic.
   - If only d or e is true, use default logic.
   - If neither is true, use default logic.

## Cautions
- **Condition a takes precedence over b and c** in the evaluation sequence.
- **Hechuan Hotel is excluded** if condition d is true and all prior conditions (a, b, c) are false.
- **Qinglan Hotel is selected** only if condition c is the first true condition.
- **Yunbo Hotel is selected** only if condition a is true and the intercity leg is a train.
- **Default logic** is only used when all conditions a, b, c are false.
- Ensure all condition parameters (meeting time, intercity leg, nights, arrival time, first visit, multiple people) are correctly interpreted from the itinerary.

Current observations and environment feedback always override this skill.