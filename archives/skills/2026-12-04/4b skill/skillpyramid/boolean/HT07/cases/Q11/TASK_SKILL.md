# Hotel Selection Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions a-f in sequence.

## Possible Strategies
Evaluate the six facts (a-f) in order to determine the first applicable condition. Apply the corresponding hotel from the retrieved skills. If no condition is met, use the default.

## Retrieved Lessons
- **HT-ht07-h13**: If condition a (meeting before 09:00) is true, select Songting Hotel.
- **HT-ht07-h17**: If condition a (meeting before 09:00) is true, select Hechuan Hotel.
- **HT-ht07-h14**: If conditions b (train) and d (arrival after 22:00) are true, select Hechuan Hotel.
- **HT-ht07-h02**: If condition a is true, select Songting Hotel (but this conflicts with HT-ht07-h17).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - **True**: Meeting at 08:45 → **a is true**.
   - **Action**: Apply hotel based on condition a.
2. **Check condition b**: Final intercity leg is a train (not flight or car).
   - **False**: Final leg is a flight → **b is false**.
3. **Check condition c**: Booking covers at least three consecutive nights.
   - **True**: 4 nights → **c is true**.
4. **Check condition d**: Hotel arrival at or after 22:00 on check-in date.
   - **True**: Arrival at 00:20 → **d is true**.
5. **Check condition e**: First visit to the city.
   - **True**: Lead guest is visiting for the first time → **e is true**.
6. **Check condition f**: At least two people on the trip.
   - **False**: Only the lead guest → **f is false**.

**First true condition is a**, so the hotel is selected based on condition a. However, conflicting retrieved skills (HT-ht07-h13 and HT-ht07-h17) indicate that the correct hotel for a is **Hechuan Hotel** (based on HT-ht07-h17's example where a was true and the correct hotel was Hechuan).

## Cautions
- Ensure conditions are evaluated in strict order. Conflicting skills may require re-evaluation of facts.
- If a is true, prioritize HT-ht07-h17's guidance (Hechuan Hotel) over HT-ht07-h13's (Songting Hotel) due to the example where a was true and Hechuan was correct.
- If d is also true (arrival after 22:00), it may override a, but in this case, a is the first true condition.