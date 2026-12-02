# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the first true condition from a set of criteria related to trip details and arrival specifics.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and use the first true one. If none are true, apply the default. Conditions relate to meeting time, transportation type, stay duration, arrival time, first visit, and party size.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** If true, the hotel is "Songting Hotel" (HT-ht01-h07). However, if the meeting starts at exactly 09:00, this condition is false.
- **Condition c (three consecutive nights):** If true, the hotel is "Hechuan Hotel" (HT-ht01-h15).
- **Default (when a, b, c are false):** Select "Qinglan Hotel" if the lead guest is not visiting for the first time (e is false) and the party size is at least two (f is true) (HT-ht01-h12).

## Execution Checklist
1. **Check condition a:** Is the meeting strictly before 09:00 on the morning after check-in?  
   - If true, select "Songting Hotel".  
   - If false, proceed to condition b.  

2. **Check condition b:** Is the lead guest's final intercity leg a train (not coach, flight, or car)?  
   - If true, select "Yunbo Hotel" (based on train arrival rules).  
   - If false, proceed to condition c.  

3. **Check condition c:** Does the booking cover at least three consecutive nights?  
   - If true, select "Hechuan Hotel".  
   - If false, proceed to condition d.  

4. **Check condition d:** Is the hotel arrival at or after 22:00 on the check-in date?  
   - If true, select "Qinglan Hotel".  
   - If false, proceed to condition e.  

5. **Check condition e:** Is this the lead guest's first visit to the destination city?  
   - If true, select "Yunbo Hotel".  
   - If false, proceed to condition f.  

6. **Check condition f:** Are there at least two people on the trip, including the lead guest?  
   - If true, select "Qinglan Hotel".  
   - If false, select "Hechuan Hotel" (default).  

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d → e → f).  
- Verify arrival time and transportation type accurately.  
- Consider all six facts as they map to the conditions.  
- If the lead guest arrives by coach (condition b is false), prioritize condition c (three nights) or d (arrival time).  
- If the meeting starts exactly at 09:00, condition a is false.  
- Always prioritize the first true condition, even if other conditions are also true.  
- Current observations and environment feedback always override this skill.