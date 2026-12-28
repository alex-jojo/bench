# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions, including arrival method, meeting time, and trip duration.

## Possible Strategies
Evaluate the lead guest's travel conditions in order (a, b, c) to determine the hotel. If none apply, use the default. Conditions include meeting time, arrival method, and trip length.

## Retrieved Lessons
- Use condition a for meetings before 09:00 (select Yunbo Hotel).
- Use condition b for train arrivals (select Hechuan Hotel).
- Use condition c for three-night stays (select Hechuan Hotel).
- Prioritize the first true condition (a, b, c) over others.

## Execution Checklist
1. **Check condition a**: Is the meeting before 09:00 on the day after check-in?  
   - The meeting starts at 08:20, so **condition a is true**.  
   - Select **Yunbo Hotel** as per condition a.  
   - **No need to check conditions b or c** since a is true.

2. **Check condition b**: Is the arrival by train?  
   - The lead guest arrives by train, so **condition b is true**.  
   - However, **condition a is evaluated first**, so this step is skipped.

3. **Check condition c**: Does the trip cover at least three consecutive nights?  
   - The trip is 5 nights, so **condition c is true**.  
   - Again, **condition a is true and takes precedence**, so this step is skipped.

4. **Default**: If none of a, b, c are true, select the default hotel (Qinglan Hotel).  
   - Not applicable here since condition a is true.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Verify arrival time and method against the task description.  
- If condition a is true, it overrides conditions b and c.  
- The lead guest's solo travel (f = false) does not affect the selection as it is not part of the three conditions.  

Current observations and environment feedback always override this skill.