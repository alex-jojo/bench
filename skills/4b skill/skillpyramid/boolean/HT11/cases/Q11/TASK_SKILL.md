# Hotel Selection Based on Train Arrival and Meeting Time

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's train arrival and meeting time conditions, following the company's travel policy.

## Possible Strategies
Evaluate conditions a, b, and c in order. If condition a (meeting before 09:00) is true, select Hechuan Hotel. If condition b (train arrival) is true, select Hechuan Hotel. If condition c (three consecutive nights) is true, select Hechuan Hotel. If none apply, use the default.

## Retrieved Lessons
- HT-ht11-h15: Select Hechuan Hotel if condition a (meeting before 09:00) is true.
- HT-ht11-h20: Select Hechuan Hotel if condition b (train arrival) is true.
- HT-ht11-h11: Use Hechuan Hotel if conditions c or b are true, otherwise evaluate a, d, or default.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - In this case, the meeting starts at 08:30, which is before 09:00 → **Condition a is true**.  
   - Select **Hechuan Hotel** as per HT-ht11-h15.  

2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - The planned route is a high-speed train → **Condition b is true**.  
   - However, since condition a is already true, this step is redundant.  

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The stay is for one night → **Condition c is false**.  

4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival at 23:00 → **Condition d is true**.  
   - However, condition a takes precedence, so this step is not used.  

5. **Default**: If all conditions are false, select the default hotel.  
   - Not applicable here since condition a is true.  

## Cautions
- Always evaluate conditions in order (a → b → c → default).  
- Prioritize condition a if met, as it overrides other conditions.  
- Ensure the stay duration and arrival time align with the conditions.  
- If the stay is shorter than three nights, condition c is false and does not apply.  

Current observations and environment feedback always override this skill.