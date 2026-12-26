# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the evaluation of conditions a, b, c, d, e, f in priority order, with the default applied if none are met.

## Possible Strategies
Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three-night stay) in sequence. If any condition is true, select the corresponding hotel. If none are true, use the default.

## Retrieved Lessons
- HT-ht12-h01: When condition a is true, select Songting Hotel.
- HT-ht12-h12: When condition a is true, select Songting Hotel.
- HT-ht12-h15: When condition b is true (train arrival), select Songting Hotel.
- HT-ht12-h19: When conditions c (three-night stay) and d (arrival after 22:00) are true, and f (at least two people) is false, select Songting Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - In this case, the first meeting starts at 08:59, so **a is true**.  
   - **Select Songting Hotel** as per condition a.  

2. **If a is false**, check condition b: Lead guest arrives by train (conventional passenger train).  
   - In this case, **b is true** (arrival by train), but since a is already true, this step is skipped.  

3. **If b is false**, check condition c: Booking covers at least three consecutive nights.  
   - The booking is for 3 nights, so **c is true**, but again, a is already true.  

4. **If c is false**, check condition d: Hotel arrival at or after 22:00.  
   - Arrival is at 21:59, so **d is false**.  

5. **If d is false**, check condition e: First visit to the destination city.  
   - Lead guest has visited before, so **e is false**.  

6. **If e is false**, check condition f: At least two people on the trip.  
   - Only the lead guest is traveling, so **f is false**.  

7. **If all conditions are false**, use the default hotel (Qinglan Hotel).  

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c → d → e → f).  
- Ensure the lead guest's status (e.g., first visit, number of travelers) is correctly applied.  
- If the first true condition is a (meeting before 09:00), Songting Hotel is selected.  
- If the first true condition is b (train arrival), Songting Hotel is selected.  
- If the first true condition is c (three-night stay) and d (arrival after 22:00) are true, and f is false, Songting Hotel is selected.  

Current observations and environment feedback always override this skill.