# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip under the company's travel policy, considering the lead guest's itinerary and conditions.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. Use the first true condition to determine the hotel. If all conditions are false, use the default. The conditions and default map to four hotel options.

## Retrieved Lessons
- HT-ht07-h11: Use Songting Hotel when condition a (meeting time < 09:00) is true.
- HT-ht07-h13: Delegates to condition evaluation logic when condition a is true.
- HT-ht07-h06: Select Songting Hotel for train arrivals (condition b true).
- HT-ht07-h16: Use Hechuan Hotel for three-night stays (condition c true) if other conditions are false.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - Meeting time: 08:59 → **True**.  
   - Use Songting Hotel (condition a true).  

2. **Check condition b**: Final intercity leg is a train.  
   - Arrival by coach → **False**.  

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - 3 nights → **True**, but condition a already overrides.  

4. **Check condition d**: Hotel arrival at or after 22:00.  
   - Arrival at 21:59 → **False**.  

5. **Check condition e**: First visit to destination.  
   - Lead guest has visited before → **False**.  

6. **Check condition f**: At least two people on trip.  
   - 2 travelers → **True**, but condition a already overrides.  

**Final Decision**: Condition a is true → Select **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in order.  
- Verify that each fact is used exactly once across conditions.  
- Current observations and environment feedback always override this skill.