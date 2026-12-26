# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a-f in order, using the first true condition to determine the hotel. If all conditions are false, use the default option.

## Possible Strategies
1. Evaluate conditions in strict order: a > b > c > d > e > f.
2. Use the first true condition to select the corresponding hotel.
3. If all conditions are false, default to Qinglan Hotel.

## Retrieved Lessons
- **condition-evaluation-process**: Conditions must be evaluated in strict order (a > b > c > d > e > f).
- **HT-ht07-h06**: Selects Songting Hotel when condition b (train arrival) is true.
- **HT-ht07-h14**: Selects Hechuan Hotel when condition b is true.
- **HT-ht07-h16**: Overrides for conditions c (3 consecutive nights) and d (arrival after 22:00).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.
   - **True**: Meeting starts at 08:59 → Condition a is true.
2. **Check condition b**: Lead guest arrives by train (true) or coach (false).
   - **False**: Arrival is by coach → Condition b is false.
3. **Check condition c**: Booking covers at least three consecutive nights.
   - **True**: Booking is for 3 consecutive nights → Condition c is true.
4. **Check condition d**: Hotel arrival time is at or after 22:00 on check-in date.
   - **False**: Arrival is at 21:59 → Condition d is false.
5. **Check condition e**: Lead guest's first visit to the destination.
   - **True**: First visit → Condition e is true.
6. **Check condition f**: At least two people on the trip.
   - **True**: 2 travelers → Condition f is true.

**First True Condition**: Condition a (meeting at 08:59) is the first true condition.

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c > d > e > f).
- Verify arrival times against 22:00 cutoff for condition d.
- Confirm intercity transport type (coach vs train) for condition b.
- If condition a is true but no explicit hotel mapping exists, default to Qinglan Hotel.

Current observations and environment feedback always override this skill.