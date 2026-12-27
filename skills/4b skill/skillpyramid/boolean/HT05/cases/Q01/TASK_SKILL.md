# Hotel Selection for Business Trip

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy and itinerary conditions.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, apply the corresponding hotel selection rule. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **Condition a (meeting before 09:00 on the day after check-in)**: If true, the hotel is determined by the lead guest's first visit status (e) and intercity transport type (b). If a is true, the hotel is not "Qinglan Hotel" (correct label ruled out by feedback).
- **Condition b (intercity transport is train)**: If true, the hotel is selected based on the lead guest's first visit status (e) and arrival time (d). The correct hotel is "Qinglan Hotel" in this scenario.
- **Condition c (three consecutive nights)**: If true, the hotel is determined by the first visit (e) and arrival timing (d). The correct hotel is "Hechuan Hotel".

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in. 
   - Meeting at 08:45 → **True**.
2. **Check condition b**: Intercity transport is train.
   - Transport is flight → **False**.
3. **Check condition c**: Booking covers three consecutive nights.
   - Trip is for one night → **False**.
4. **Check condition d**: Arrival after 22:00.
   - Arrival at 20:40 → **False**.
5. **Check condition e**: First visit to the destination city.
   - Lead guest has visited before → **False**.
6. **Check condition f**: At least two people on the trip.
   - Only lead guest → **False**.

Since condition a is true, the hotel is determined by the lead guest's first visit status (e) and intercity transport type (b). However, the lead guest has visited before (e is false) and the transport is a flight (b is false). The correct hotel is **Hechuan Hotel** based on the first true condition (a) and the lead guest being alone (f is false).

## Cautions
- Ensure the correct condition is evaluated first, and verify all facts match the scenario.
- Avoid assuming the default when a condition is true.
- If condition a is true but the submission is incorrect, check condition d (arrival after 22:00) or condition e (first visit) for alternative mappings.
- Current observations and environment feedback always override this skill.