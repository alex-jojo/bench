# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c) or default, with priority given to train arrival (condition b) when applicable.

## Possible Strategies
1. Evaluate conditions a, b, c in order. The first true condition determines the hotel.
2. If condition b (train arrival) is true, select Hechuan Hotel.
3. If condition a (meeting before 09:00) is true, select Yunbo Hotel.
4. If condition c (three consecutive nights) is true, select Hechuan Hotel.
5. If none of the conditions are true, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht09-h01**: When condition b (train arrival) is true, select Hechuan Hotel.
- **HT-ht09-h05**: If condition d (arrival after 22:00) is true, select Songting Hotel.
- **HT-ht09-h18**: If condition c (three consecutive nights) is true, select Hechuan Hotel.

## Execution Checklist
1. **Check condition a**: Is the meeting before 09:00 on the day after check-in?  
   - If true, select **Yunbo Hotel**.  
2. **Check condition b**: Is the lead guest arriving by train?  
   - If true, select **Hechuan Hotel**.  
3. **Check condition c**: Does the stay cover at least three consecutive nights?  
   - If true, select **Hechuan Hotel**.  
4. **Default**: If none of the above, select **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- If condition b is true, it overrides other conditions.  
- Verify arrival time and method match the criteria for condition b or d.  
- The lead guest's first visit (condition e) and group size (condition f) are not directly applicable here but may influence other conditions.  

Current observations and environment feedback always override this skill.