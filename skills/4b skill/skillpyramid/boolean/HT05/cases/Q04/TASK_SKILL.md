# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip based on arrival method, meeting timing, and booking constraints, following the company's travel policy.

## Possible Strategies
1. Evaluate conditions in order: a (meeting timing), b (train arrival), and c (booking duration). Use the first true condition to determine the hotel.
2. If condition a is true (meeting before 09:00) and condition b is false (not a train arrival), select Yunbo Hotel.
3. If condition b is true (train arrival), delegate to the train-arrival-hechuan skill.
4. If none of the above conditions apply, use the default hotel selection.

## Retrieved Lessons
- **HT-ht05-h17**: Select Yunbo Hotel when condition a is true and condition b is false.
- **HT-ht05-h01**: Prioritize train arrivals (condition b) over meeting timing (condition a).
- **HT-ht05-h05**: Select Hechuan Hotel specifically for train arrivals (condition b is true).

## Execution Checklist
1. **Check condition a**: Is the meeting start time before 09:00 on the morning after check-in?  
   - In this case: **True** (meeting starts at 08:59).
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - In this case: **False** (arrived by coach).
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - In this case: **True** (3 nights).
4. **Apply condition a**: Since condition a is true and condition b is false, select **Yunbo Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c).  
- Confirm the lead guest's arrival method (train vs. coach) and meeting timing match the scenario.  
- If condition b is true, delegate to the train-arrival-hechuan skill for Hechuan Hotel.  
- The default option is used only if all three conditions (a, b, c) are false.  

Current observations and environment feedback always override this skill.