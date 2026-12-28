# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's trip details, including arrival method, meeting time, and other relevant conditions.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, select the corresponding hotel. If none are true, use the default. The conditions are:
- **a**: Meeting starts strictly before 09:00 on the morning after check-in.
- **b**: Final intercity leg is a train (not bus, flight, or car).
- **c**: Booking covers at least three consecutive nights.

## Retrieved Lessons
- **Condition b (train arrival)**: Select Yunbo Hotel when the lead guest's final intercity leg is a train.
- **Condition a (meeting time)**: Select Qinglan Hotel if the meeting starts before 09:00 on the day after check-in.
- **Condition c (three nights)**: Select Hechuan Hotel if the booking covers at least three nights.
- **Default**: Select Songting Hotel if none of the conditions are met.

## Execution Checklist
1. **Check condition a**:  
   - Meeting starts before 09:00 on the day after check-in?  
   - **True**: Select Qinglan Hotel.  
   - **False**: Proceed to check condition b.

2. **Check condition b**:  
   - Final intercity leg is a train?  
   - **True**: Select Yunbo Hotel.  
   - **False**: Proceed to check condition c.

3. **Check condition c**:  
   - Booking covers at least three consecutive nights?  
   - **True**: Select Hechuan Hotel.  
   - **False**: Use the default.

4. **Default**:  
   - Select Songting Hotel if none of the conditions are met.

## Cautions
- Conditions are evaluated in strict order: a → b → c.  
- Ensure the lead guest's arrival time (19:30) and meeting time (08:30) align with the cutoff times for conditions.  
- If the lead guest is visiting for the first time (e is true) or there are multiple travelers (f is true), these facts do not override the condition evaluation but may influence the default selection.  
- Always prioritize the first true condition in the sequence.  
- If the stay is for one night (condition c is false), the default applies unless condition a or b is true.  

Current observations and environment feedback always override this skill.