# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating the trip's conditions.

## Possible Strategies
Evaluate the trip's conditions in order (a, b, c, d, e, f) to determine the hotel. If none are true, use the default. The conditions include meeting time, transportation type, stay duration, arrival time, first visit, and trip size.

## Retrieved Lessons
- HT-ht12-h19: Selects Songting Hotel when conditions d (arrival after 22:00) and c (three-night stay) are true.
- HT-ht12-h09: Selects Hechuan Hotel when condition a (meeting before 09:00) is true.
- HT-ht12-h15: Selects Songting Hotel when condition b (train arrival) is true.
- HT-ht12-h12: Selects Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht12-h01: Selects Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht12-h10: Evaluates conditions a-f in priority order to select hotel based on first true condition.

## Execution Checklist
1. **Check Meeting Time (Condition a)**: Meeting starts strictly before 09:00 on the morning after check-in. If true, select Hechuan Hotel (HT-ht12-h09).  
   - Meeting is at 09:30 → **False**.

2. **Check Transportation Type (Condition b)**: Lead guest's final intercity leg is a train. If true, select Songting Hotel (HT-ht12-h15).  
   - Transportation is a flight → **False**.

3. **Check Stay Duration (Condition c)**: Booking covers at least three consecutive nights. If true, select Songting Hotel (HT-ht12-h19).  
   - Stay is 3 nights → **True**. **Select Songting Hotel**.

4. **Check Arrival Time (Condition d)**: Arrival at or after 22:00 on check-in date. If true, select Songting Hotel (HT-ht12-h19).  
   - Arrival is at 19:30 → **False**.

5. **Check First Visit (Condition e)**: First visit to the destination city. If true, select Hechuan Hotel (HT-ht12-h09).  
   - First visit → **True**, but **Condition c is already true** and takes priority.

6. **Check Trip Size (Condition f)**: At least two people on the trip. If true, select Songting Hotel (HT-ht12-h19).  
   - Only lead guest → **False**.

## Cautions
- Ensure conditions are evaluated in order (a, b, c, d, e, f).  
- Use the first true condition to select the hotel.  
- If all conditions are false, use the default (Songting Hotel).  
- The lead guest is traveling alone (f is true), so check for conditions that apply to single travelers.  
- The stay is for three nights (c is true), so check conditions that apply to three-night stays.  
- The arrival is at 19:30, which is before 22:00 (d is false), so condition d is not applicable.  
- The meeting is at 09:30, which is after 09:00 (a is false), so condition a is not applicable.  
- The transportation is a flight (b is false), so condition b is not applicable.  
- The first visit is true (e is true), so check conditions that apply to first visits.  

Current observations and environment feedback always override this skill.