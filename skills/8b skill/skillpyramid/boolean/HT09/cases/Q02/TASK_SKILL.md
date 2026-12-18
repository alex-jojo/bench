# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a, b, and c in order, prioritizing the first true condition, and using the default if all conditions are false.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in.  
   - **True**: Select **Yunbo Hotel** (based on condition a).  
   - **False**: Proceed to evaluate condition b.  

2. **Evaluate Condition b**: Verify if the lead guest's intercity leg is a train.  
   - **True**: Select **Qinglan Hotel** (based on condition b).  
   - **False**: Proceed to evaluate condition c.  

3. **Evaluate Condition c**: Confirm the booking covers at least three consecutive nights.  
   - **True**: Select **Hechuan Hotel** (based on condition c).  
   - **False**: Use the default hotel selection.  

4. **Default**: If all conditions are false, select **Songting Hotel**.  

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Prioritize **Yunbo Hotel** when true (HT-ht09-h07).  
- **Condition b (train arrival)**: Prioritize **Qinglan Hotel** when true (ht-ht09-h01).  
- **Condition c (three consecutive nights)**: Prioritize **Hechuan Hotel** when true (HT-ht09-h05).  
- **Default**: Use **Songting Hotel** if all conditions are false (HT-ht09-h05).  

## Execution Checklist
1. **Check Meeting Time**: Confirm the first meeting starts at 08:20 (condition a = **true**).  
2. **Check Arrival Method**: Confirm the lead guest arrives by train (condition b = **true**).  
3. **Check Booking Duration**: Confirm the trip spans 5 consecutive nights (condition c = **true**).  
4. **Resolve Conflict**: Since condition a is true, select **Yunbo Hotel** as the first true condition.  

## Cautions
- **Condition Overlap**: Ensure the first true condition is prioritized, even if other conditions (e.g., b) are also true.  
- **Default Logic**: Only apply the default if all conditions (a, b, c) are false.  
- **Group Size**: Since the lead guest is traveling alone (f = false), avoid selecting hotels requiring group discounts.  

Current observations and environment feedback always override this skill.