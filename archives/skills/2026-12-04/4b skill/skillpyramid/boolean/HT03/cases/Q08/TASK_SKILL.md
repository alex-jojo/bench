# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip based on the lead guest's travel conditions and first-time visit status.

## Possible Strategies
Evaluate the three conditions in order: a (meeting timing), b (travel mode), c (stay duration), d (arrival time), e (first visit), and f (trip size). Use the first true condition or the default if all are false.

## Retrieved Lessons
- HT-ht03-h16: Select Hechuan Hotel when the lead guest is visiting the city for the first time (e = true) and the stay covers at least three consecutive nights (c = true).
- HT-ht03-h05: Use the default (Qinglan Hotel) if none of the conditions are true.
- HT-ht03-h12: Prioritize train-based travel (b = true) for Hechuan Hotel.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting starts at 09:30 → **False**.

2. **Check Condition b**: Final intercity leg is a train.  
   - Final leg is a flight → **False**.

3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - Stay is one night → **False**.

4. **Check Condition d**: Arrival at 22:00 or later.  
   - Arrival at 19:30 → **False**.

5. **Check Condition e**: First visit to the city.  
   - Lead guest is visiting for the first time → **True**.

6. **Check Condition f**: At least two people on the trip.  
   - Only the lead guest → **False**.

**First true condition is e (first visit)**.  
- According to HT-ht03-h16, if e is true and c is false, the default is used.  
- Default is Qinglan Hotel (from HT-ht03-h05).

## Cautions
- Ensure conditions are evaluated in order.  
- Default applies only when all three conditions are false.  
- Adjust based on environment feedback and specific trip details.