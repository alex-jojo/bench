# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (early meeting), b (train arrival), and c (multi-night stay) in order. Use the first true condition to select the hotel. If none are true, use the default option.

## Possible Strategies
1. Check if the meeting starts before 09:00 on the day after check-in (condition a). 
2. If a is false, determine if the lead guest arrived via train (condition b). 
3. If b is false, verify if the booking covers three consecutive nights (condition c). 
4. Apply the first true condition's hotel mapping. 

## Retrieved Lessons
- **Condition a (early meeting)**: If true, select **Hechuan Hotel** (ht-ht05-h11). 
- **Condition b (train arrival)**: If a is false and b is true, select **Yunbo Hotel** (ht-ht05-h12). 
- **Condition c (multi-night stay)**: If prior conditions are false and c is true, select **Songting Hotel** (ht-ht05-h05). 
- **Default**: If all conditions are false, use **Qinglan Hotel** (condition-evaluation-process). 

## Execution Checklist
1. **Check condition a**: The first meeting starts at 08:30 (before 09:00), so **a = true**. 
2. **Evaluate condition a**: Since **a = true**, select **Hechuan Hotel** (per ht-ht05-h11). 
3. **Verify no higher-priority conditions**: Conditions b, c, d, e, f are irrelevant here due to condition order. 
4. **Final selection**: **Hechuan Hotel** is chosen as the first true condition (a) is met. 

## Cautions
- Prioritize **condition a** over **b** or **e** due to evaluation order. 
- Ensure **arrival time** (19:30) does not trigger **condition d** (arrival at or after 22:00). 
- Confirm **condition e** (first visit) and **f** (two people) are true but do not override earlier conditions. 

Current observations and environment feedback always override this skill.