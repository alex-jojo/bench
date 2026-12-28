# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c, d, e, f) with train arrival (b) overriding other conditions.

## Possible Strategies
Evaluate the conditions in order: a (meeting before 09:00), b (train arrival), c (three nights). If none are true, apply default rules based on d (arrival time), e (first visit), and f (group size).

## Retrieved Lessons
- **HT-ht09-h01**: Select Hechuan Hotel when condition b (train arrival) is true.
- **HT-ht09-h05**: Select Songting Hotel when condition d (arrival after 22:00) is true.
- **HT-ht09-h06**: Use default logic when conditions a, b, c are false, evaluating d, e, f in order.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - **False** (meeting at 14:00).
2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - **False** (flight followed by metro).
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **False** (one night).
4. **Check condition d**: Hotel arrival at or after 22:00 on check-in date.  
   - **False** (arrival at 20:40).
5. **Check condition e**: First visit to the destination city.  
   - **False** (lead guest has visited before).
6. **Check condition f**: At least two people on the trip.  
   - **True** (three travelers).

**Decision**: Since conditions a, b, c are false, apply default rules based on d, e, f. Condition f is true, so select the hotel associated with f (group size ≥2).

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d → e → f).
- Default logic must account for all six facts exactly once.
- If condition b (train arrival) is true, override other conditions and select Hechuan Hotel.
- If condition d (arrival after 22:00) is true, select Songting Hotel.
- If condition f (group size ≥2) is true, select Qinglan Hotel as the default.

Current observations and environment feedback always override this skill.