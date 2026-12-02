# Hotel Selection Based on Condition B

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel when the lead guest's train intercity leg (condition b = true) is the first true condition in the condition evaluation sequence.

## Possible Strategies
1. Evaluate conditions in strict priority order: a > b > c > d > e > f.
2. If condition b (train arrival) is the first true condition, select Hechuan Hotel.
3. If other conditions are true first, follow their respective mappings.
4. Default to Qinglan Hotel if all conditions are false.

## Retrieved Lessons
- **HT-ht07-h14**: Selects Hechuan Hotel when condition b is the first true condition.
- **HT-ht07-h06**: Selects Songting Hotel when condition b is true, but only if it is not the first true condition.
- **condition-evaluation-process**: Enforces strict condition ordering (a > b > c > d > e > f).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - **Result**: False (meeting at 14:00).
2. **Check condition b**: Lead guest's final intercity leg is a train (high-speed train).  
   - **Result**: True (route includes high-speed train).
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **Result**: False (only one night).
4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - **Result**: False (arrival is 00:20 on the day after check-in).
5. **Check condition e**: Lead guest's first visit to the destination.  
   - **Result**: False (has visited before).
6. **Check condition f**: At least two people on the trip.  
   - **Result**: False (only the lead guest).

**First true condition**: `b` (train arrival).  
**Mapped hotel**: Hechuan Hotel (per HT-ht07-h14).

## Cautions
- Conflicts between condition mappings (e.g., HT-ht07-h06 vs. HT-ht07-h14) are resolved by prioritizing condition order.
- Ensure strict adherence to condition evaluation sequence (a > b > c > d > e > f).
- Default to Qinglan Hotel only if all conditions are false.