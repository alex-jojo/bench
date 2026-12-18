# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (three consecutive nights) in order. Use the first true condition to select the hotel. If all are false, use the default.

## Possible Strategies
1. **Check Condition a**: Determine if the first meeting starts strictly before 09:00 on the day after check-in. If true, select **Qinglan Hotel**.
2. **Check Condition b**: Verify if the lead guest arrives by train. If true, evaluate further but defer to condition a if already true.
3. **Check Condition c**: Confirm if the booking covers at least three consecutive nights. If true, select **Hechuan Hotel** (only if conditions a and b are false).
4. **Default**: If all conditions are false, use the default hotel (not explicitly specified here but implied by the task structure).

## Retrieved Lessons
- **Condition a (early meeting)**: If true, select **Qinglan Hotel** (HT-ht08-h09).  
- **Condition b (train arrival)**: If true, use the condition-evaluation-workflow but defer to condition a if it is also true (HT-ht08-h01).  
- **Condition c (three consecutive nights)**: If true and no higher-priority conditions are met, select **Hechuan Hotel** (HT-ht08-h10).  

## Execution Checklist
- **Check Meeting Time**: Confirm the first meeting starts at 08:20 (before 09:00), satisfying condition a.  
- **Check Arrival Method**: Verify the lead guest arrives by train (condition b = true).  
- **Check Stay Duration**: Confirm the trip spans 5 consecutive nights (condition c = true).  
- **Evaluate Order**: Prioritize condition a over b and c. Since condition a is true, select **Qinglan Hotel**.  

## Cautions
- **Condition Order**: Always evaluate conditions in sequence (a → b → c). Even if multiple conditions are true, the first true condition determines the selection.  
- **Train Arrival (b)**: While condition b is true, it is overridden by condition a.  
- **Stay Duration (c)**: Condition c is true but not prioritized over a.  
- **First Visit (e)**: The lead guest has visited before, so condition e is false and does not influence the selection.  

Current observations and environment feedback always override this skill.