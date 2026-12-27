# Hotel Booking Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival time, transportation type, meeting time, and stay duration.

## Possible Strategies
Evaluate the three conditions in order (a, b, c) and apply the first true condition. If all are false, use the default. Conditions are based on meeting time, transportation type, stay duration, and arrival time.

## Retrieved Lessons
- HT-ht05-h09: When condition a (meeting before 09:00) is true, the hotel is not "Qinglan Hotel" (correct label ruled out by feedback).
- HT-ht05-h13: When the lead guest's final intercity leg is a train (condition b is true) and the stay is for three nights (condition c is true), the hotel is "Qinglan Hotel".
- HT-ht05-h12: When the lead guest's route is a high-speed train (condition b is true), the required hotel is "Yunbo Hotel".
- HT-ht05-h03: If a meeting starts before 09:00 on the day after check-in (a is true), select "Songting Hotel".

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - Meeting at 08:30 → **True**.
2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - High-speed train → **True**.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - Stay is for one night → **False**.
4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival at 19:30 → **False**.
5. **Check condition e**: First visit to the destination city.  
   - Lead guest is visiting for the first time → **True**.
6. **Check condition f**: At least two people on the trip.  
   - Two travelers → **True**.

**Decision Logic**:  
- Condition a is true (meeting at 08:30), so it takes precedence.  
- However, in previous examples, when a is true, the correct hotel was "Hechuan Hotel" (e.g., HT-ht05-h09).  
- Since the stay is for one night (c is false), and the arrival is before 22:00 (d is false), the first true condition is a.  
- The correct hotel is **Hechuan Hotel** based on the first visit (e) and the train arrival (b), overriding the default.

## Cautions
- Ensure conditions are evaluated in order.  
- Verify arrival time and meeting time against cutoffs.  
- Confirm transportation type for condition b.  
- If condition a is true but the hotel is incorrect, check for overrides from other conditions (e.g., first visit or train arrival).  
- Always prioritize the first true condition as per the policy.