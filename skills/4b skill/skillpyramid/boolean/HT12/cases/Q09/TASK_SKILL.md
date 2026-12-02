# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on company travel conditions and trip details.

## Possible Strategies
Evaluate conditions a, b, c in order. If none are true, apply default based on remaining facts d, e, f.

## Retrieved Lessons
- HT-ht12-h15 (train arrival): Condition b is false (flight arrival).
- HT-ht12-h19 (three-night stay): Condition c is false (only one night).
- HT-ht12-h01 (early meeting): Condition a is false (meeting at 14:00).
- HT-ht12-h11 (first visit): Condition e is false (lead guest has visited before).

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00? (False, meeting at 14:00)
2. **Check condition b**: Train arrival? (False, flight arrival)
3. **Check condition c**: Three-night stay? (False, one night)
4. **Check condition d**: Arrival after 22:00? (False, 20:40)
5. **Check condition e**: First visit? (False, lead guest has visited before)
6. **Check condition f**: At least two travelers? (True, three travelers)

## Cautions
- Ensure conditions are evaluated in strict order.
- Verify arrival time against 22:00 cutoff.
- Confirm traveler count for condition f.
- Default is applied when none of a, b, c are true. Since f is true (three travelers), the default is likely Hechuan Hotel based on the priority of condition f in the fallback logic.