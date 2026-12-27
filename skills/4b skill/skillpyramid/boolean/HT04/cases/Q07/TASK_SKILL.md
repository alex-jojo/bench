# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's trip details and conditions.

## Possible Strategies
Evaluate the six conditions in order of priority (a, b, c, d, e, f). The first true condition determines the hotel. If all are false, use the default (fourth option).

## Retrieved Lessons
- HT-ht04-h07: Use condition a (meeting before 09:00) to delegate to shared evaluation.
- HT-ht04-h16: Select Songting Hotel when condition a is true.
- HT-ht04-h03: Use condition b (train arrival) for hotel selection.
- HT-ht04-h18: Use condition b (train arrival) for hotel selection.
- condition-evaluation-hotel-selection: Evaluate all six conditions in order.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.
   - True (08:45 meeting time).
   - Use condition a to select Songting Hotel.
2. **Check Condition b**: Final intercity leg is a train.
   - False (flight + metro).
   - Skip.
3. **Check Condition c**: Booking covers ≥3 nights.
   - False (only one night).
   - Skip.
4. **Check Condition d**: Arrival at or after 22:00 on check-in date.
   - True (00:20 arrival).
   - Skip (condition a already triggered).
5. **Check Condition e**: First visit to destination.
   - False (guest has visited before).
   - Skip.
6. **Check Condition f**: At least two people on trip.
   - False (only lead guest).
   - Skip.

## Cautions
- Ensure conditions are evaluated in strict order (a-f).
- Use the default only if all three conditions (a, b, c) are false.
- Verify that the selected hotel matches the first true condition's rule.
- The default is the fourth option (Qinglan Hotel) if no conditions apply.