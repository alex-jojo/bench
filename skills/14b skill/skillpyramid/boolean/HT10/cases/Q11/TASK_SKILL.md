# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings, using structured evaluation logic.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. The first true condition determines the hotel selection. If all conditions are false, use the default hotel.

## Retrieved Lessons
- HT-ht10-h07: When conditions c (three consecutive nights) and e (first visit) are both true, select Qinglan Hotel.
- condition-d-to-yunbo-hotel-mapping: When condition d (arrival after 22:00) is true, select Yunbo Hotel.
- HT-ht10-h08: When condition a (meeting before 09:00) is true, select Qinglan Hotel.

## Execution Checklist
1. **Check condition a**: The first meeting starts strictly before 09:00 on the morning after check-in. 
   - If true, select Qinglan Hotel (from HT-ht10-h08).
2. **If condition a is false**, check condition d: Arrival is at or after 22:00 on the check-in date.
   - If true, select Yunbo Hotel (from condition-d-to-yunbo-hotel-mapping).
3. **If conditions a and d are false**, check if conditions c (three consecutive nights) and e (first visit) are both true.
   - If true, select Qinglan Hotel (from HT-ht10-h07).
4. **If all conditions are false**, select the default hotel (Hechuan Hotel).

## Cautions
- Ensure each of the six facts is used exactly once across the three conditions.
- The order of conditions is critical to the outcome.
- Default hotel selection must be clearly defined when all conditions are false.
- Arrival time comparisons require precise time parsing (e.g., 22:00 is cutoff).

Current observations and environment feedback always override this skill.