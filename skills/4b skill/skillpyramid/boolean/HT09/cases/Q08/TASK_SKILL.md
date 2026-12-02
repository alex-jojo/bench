# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's intercity travel mode and trip details, following company policy conditions.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). If true, select Hechuan Hotel.
2. If condition b is false, evaluate other conditions in priority order (a, c, d, e, f) to determine the hotel.

## Retrieved Lessons
- HT-ht09-h09: When condition b (train arrival) is true, select Hechuan Hotel.
- HT-ht09-h01: Evaluate conditions a-f in order to determine the first true condition.
- evaluate-first-true-condition-for-hotel: Check conditions in priority order (a → b → c → d → e → f).

## Execution Checklist
1. **Confirm intercity travel mode**: The lead guest's final leg is a high-speed train (condition b is true).
2. **Verify trip duration**: The trip is for one night (condition c is false).
3. **Check arrival timing**: Hotel arrival is at 00:20 on the day after check-in (condition d is true).
4. **Confirm first-time visit**: The lead guest has visited the city before (condition e is false).
5. **Validate group size**: Only the lead guest is traveling (condition f is false).

## Cautions
- If condition b is true (train arrival), Hechuan Hotel is selected regardless of other conditions.
- Ensure arrival timing and trip duration align with policy cutoffs.
- Verify first-time visit status and group size requirements before applying condition-based rules.
- Current observations and environment feedback always override this skill.