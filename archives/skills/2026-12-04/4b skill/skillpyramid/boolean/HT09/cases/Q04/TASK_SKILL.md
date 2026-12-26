# Evaluate Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition among a, b, c, or the default.

## Possible Strategies
1. Check condition a (meeting before 09:00 on check-in day +1).
2. If a is true, select Songting Hotel.
3. If a is false, check condition b (train arrival).
4. If b is true, select Yunbo Hotel.
5. If b is false, check condition c (≥3 nights).
6. If c is true, select Hechuan Hotel.
7. If c is false, check condition d (arrival ≥22:00).
8. If d is true, select Qinglan Hotel.
9. If d is false, check condition e (first visit).
10. If e is true, select Qinglan Hotel.
11. If all conditions are false, use the default (Yunbo Hotel).

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel**: Evaluate conditions in order and select the first true condition's hotel.
- **HT-ht09-h11**: Select Songting Hotel for condition a, Yunbo for b, Hechuan for c, Qinglan for d/e, and default for none.
- **HT-ht09-h17**: Map conditions a-f to specific hotels, prioritizing the first true condition.

## Execution Checklist
1. **Check condition a**: Is the meeting before 09:00 on the morning after check-in? (e.g., 08:59 is true, 09:00 and 09:10 are false)
2. **Check condition b**: Is the final intercity leg a train? (true for train, false for flight, bus, or car)
3. **Check condition c**: Does the booking cover at least three consecutive nights?
4. **Check condition d**: Is the arrival at or after 22:00 on check-in date?
5. **Check condition e**: Is this the lead guest's first visit?
6. **Check condition f**: Are at least two people on the trip?

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Ensure each fact (a-f) is used exactly once across the three conditions.
- If multiple conditions are true, the first one in the sequence takes precedence.
- The default (Yunbo Hotel) is only used if all conditions are false.
- Verify that the selected hotel aligns with the condition's rule and the trip's specifics.