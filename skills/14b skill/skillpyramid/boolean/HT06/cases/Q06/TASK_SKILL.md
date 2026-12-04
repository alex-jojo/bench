# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy, using conditions derived from the trip itinerary.

## Possible Strategies
Evaluate conditions in the specified order (a, d, f) and select the corresponding hotel. If all conditions are false, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht06-h03**: If condition a (meeting starts before 09:00) is true, select Songting Hotel. Avoid Qinglan Hotel when a is true.
- **HT-ht06-h11**: If conditions b (train), c (three-night stay), and d (arrival after 22:00) are true, select Yunbo Hotel.
- **HT-ht06-h17**: If conditions b (train) and f (≥2 travelers) are true, select Qinglan Hotel.

## Execution Checklist
1. **Check condition a**: Is the first meeting after check-in strictly before 09:00?
   - If **true**, select **Songting Hotel**.
2. **Check condition d**: Does the lead guest arrive at or after 22:00 on the check-in date?
   - If **true**, select the hotel mapped to **d** (requires further condition checks).
3. **Check condition f**: Are at least two people on the trip?
   - If **true**, select the hotel mapped to **f** (requires further condition checks).
4. If **none** of a, d, or f are true, select the **default hotel** (Qinglan Hotel).

## Cautions
- Ensure conditions are evaluated in the correct order (a → d → f).
- Default to Qinglan Hotel only when all conditions are explicitly false.
- Verify that the lead guest's travel method (car vs. train) affects condition b, but it is not part of the current evaluation sequence.

Current observations and environment feedback always override this skill.