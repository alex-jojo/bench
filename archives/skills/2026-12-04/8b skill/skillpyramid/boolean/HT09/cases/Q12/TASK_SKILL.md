# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on trip conditions, company policy, and standardized condition evaluation logic.

## Possible Strategies
1. Evaluate conditions a, b, and c in order.
2. If any condition is true, select the corresponding hotel.
3. If all conditions are false, apply default policy based on remaining facts.

## Retrieved Lessons
- Condition a (meeting before 09:00 post-check-in) is false (meeting at 14:00).
- Condition b (train intercity leg) is false (flight arrival).
- Condition c (three consecutive nights) is false (one night booking).
- Fact e (first visit) is false (lead guest has visited before).
- Fact f (at least two people) is true (3 travelers).
- Arrival time (20:40) is before 22:00 (condition d is false).

## Execution Checklist
1. **Check condition a**: Meeting at 14:00 → false.
2. **Check condition b**: Flight arrival → false.
3. **Check condition c**: One night booking → false.
4. **Default policy**: 
   - Since all conditions are false, apply default logic.
   - Fact f (3 travelers) indicates group travel.
   - No specific condition override applies.
   - Select **Hechuan Hotel** as the default for non-first-time visitors with group travel.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).
- Default policy may require additional factors not directly addressed by the three primary conditions.
- Verify group size (fact f) influences default selection when no conditions are met.
Current observations and environment feedback always override this skill.