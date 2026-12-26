# Hotel Condition Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel by evaluating trip details against ordered conditions (a-f) based on company policy. The four available hotels are mapped to specific condition outcomes.

## Possible Strategies
1. Parse trip details for key facts (arrival time, meeting time, guest history, travel mode, etc.)
2. Evaluate conditions in order (a → b → c) against trip facts
3. Map first true condition to corresponding hotel option
4. Apply default if no conditions are met

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Conditions must be evaluated in strict sequence (a first, then b, then c). The first true condition determines the hotel.
- **HT-ht04-h12**: When all conditions are false, the default hotel is applied. In this case, the lead guest is traveling alone (f = false), has visited the city before (e = false), and arrival time is before 22:00 (d = false).
- **HT-ht04-h05**: If condition a (meeting before 09:00) is true, the hotel might be Qinglan Hotel. If condition c (≥3 nights) is true, the hotel might be Songting Hotel. The default likely maps to Hechuan Hotel.

## Execution Checklist
1. **Evaluate condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - In this case, the meeting is at 08:45 → **a = true**
2. **If a is true**, select the hotel mapped to this condition.
   - Based on HT-ht04-h05, Qinglan Hotel is the correct mapping for a = true.
3. **If a is false**, evaluate condition b: Final intercity leg is a train.
   - The final leg is metro (local transfer) → **b = false**
4. **If b is false**, evaluate condition c: Booking covers at least three consecutive nights.
   - The booking is one night → **c = false**
5. **If all conditions are false**, apply the default hotel.
   - Not applicable here since a = true.

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c). Skipping or reordering may lead to incorrect selections.
- Default hotel is only applied when all three conditions are explicitly false.
- Specific hotel mappings for each condition are not explicitly defined in the task description but inferred from historical submissions.
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.

Current observations and environment feedback always override this skill.