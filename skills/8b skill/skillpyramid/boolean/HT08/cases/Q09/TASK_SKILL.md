# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (early meeting), b (train arrival), and c (consecutive nights) in order. If none are met, use the default option.

## Possible Strategies
1. **Check Condition a**: Determine if the first meeting starts strictly before 09:00 on the day after check-in.
2. **Check Condition b**: Verify if the lead guest arrives by train (intercity train, not bus, flight, or car).
3. **Check Condition c**: Confirm if the booking covers at least three consecutive nights.
4. **Default**: If all conditions are false, select the default hotel.

## Retrieved Lessons
- **Condition a (early meeting)**: If true, select **Qinglan Hotel** (HT-ht08-h09).
- **Condition b (train arrival)**: If true, use **Songting Hotel** (HT-ht08-h01) or **Hechuan Hotel** (HT-ht08-h17) depending on other conditions.
- **Condition c (consecutive nights)**: If true, select **Hechuan Hotel** (HT-ht08-h10).
- **Default**: Use the fourth available hotel if all conditions are false.

## Execution Checklist
1. **Evaluate Condition a**: 
   - The first meeting is at 08:20, which is before 09:00. **Condition a is true**.
   - Select **Qinglan Hotel** based on HT-ht08-h09.
2. **Verify Condition b**: 
   - The lead guest arrives by intercity train. **Condition b is true**, but it is secondary to condition a.
3. **Confirm Condition c**: 
   - The trip spans 5 consecutive nights. **Condition c is true**, but it is evaluated after a and b.
4. **Final Decision**: 
   - Since **condition a is the first true condition**, **Qinglan Hotel** is selected.

## Cautions
- **Prioritize Condition a**: Even if other conditions (b, c) are true, condition a takes precedence.
- **Avoid Conflicts**: Ensure no overlapping conditions (e.g., a and b) are misinterpreted.
- **Default Fallback**: Only use the default if all conditions (a, b, c) are false.

Current observations and environment feedback always override this skill.