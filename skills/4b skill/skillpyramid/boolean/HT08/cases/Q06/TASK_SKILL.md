# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on company travel policies, considering arrival times, transportation modes, and trip duration.

## Possible Strategies
1. Check if the lead guest's meeting starts before 09:00 on the day after check-in (condition a). If true, select Hechuan Hotel.
2. Check if the lead guest's final intercity leg is a train (condition b). If true, select Yunbo Hotel.
3. Check if the booking covers at least three consecutive nights (condition c). If true, select Qinglan Hotel.
4. If all conditions are false, select Songting Hotel as the default.

## Retrieved Lessons
- Train arrivals (condition b) prioritize Yunbo Hotel.
- First visit with early meeting (condition a) prioritizes Hechuan Hotel.
- Arrival after 22:00 (condition d) prioritizes Qinglan Hotel.

## Execution Checklist
1. **Meeting Time Check**: Verify if the first meeting is before 09:00 on the day after check-in. If true, select Hechuan Hotel.
2. **Transportation Check**: Confirm the lead guest's final intercity leg is a train. If true, select Yunbo Hotel.
3. **Trip Duration Check**: Ensure the booking covers at least three consecutive nights. If true, select Qinglan Hotel.
4. **Default Selection**: If all conditions are false, select Songting Hotel.

## Cautions
- Conditions must be evaluated in order (a → b → c). 
- Verify arrival times and transportation modes match the itinerary.
- Current observations and environment feedback always override this skill.