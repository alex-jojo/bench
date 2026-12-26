# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy, evaluating conditions related to arrival time, travel mode, trip duration, first visit status, and group size.

## Possible Strategies
1. Evaluate conditions a, b, c in order. If any are true, select the corresponding hotel.
2. If none of a, b, c are true, use the default hotel selection logic based on conditions d, e, f.

## Retrieved Lessons
- HT-ht03-h16: Select Hechuan Hotel if the booking covers at least three nights (c = true) and the lead guest is visiting for the first time (e = true), overriding if condition b (train) is true.
- HT-ht03-h15: Select Songting Hotel if a meeting starts before 09:00 on the day after check-in (a = true).
- train-arrival-hotel-selection: Select Hechuan Hotel if the lead guest's final intercity leg is a train (b = true).

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting is at 14:00, so **a = false**.

2. **Check condition b**: Final intercity leg is a train.  
   - Lead guest's route is a flight followed by metro, so **b = false**.

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - Trip covers one night, so **c = false**.

4. **Check condition d**: Arrival after 22:00 on check-in date.  
   - Arrival is at 20:40, so **d = false**.

5. **Check condition e**: First visit to the destination city.  
   - **e = true**.

6. **Check condition f**: At least two people on the trip.  
   - Three travelers, so **f = true**.

7. **Default selection**: Since a, b, c are all false, use the default logic based on e and f.  
   - **e = true** (first visit) and **f = true** (group size ≥ 2) → **Hechuan Hotel** is selected.

## Cautions
- Ensure all conditions are evaluated in order.  
- Default selection may vary based on unaccounted factors.  
- The default logic (Hechuan Hotel) is based on first visit and group size, overriding other conditions if applicable.