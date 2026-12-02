# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition in the evaluation sequence (a, b, c, or default).

## Possible Strategies
1. **Check condition a**: If the meeting starts strictly before 09:00 on the morning after check-in, select Songting Hotel via reuse of `select-songting-for-meeting-before-0900`.
2. **Check condition b**: If the lead guest arrives by train (not bus, flight, or car), and condition a is false, select Hechuan Hotel.
3. **Check condition c**: If the booking covers at least three consecutive nights, select Hechuan Hotel.
4. **Default**: If none of the above conditions apply, select Qinglan Hotel.

## Retrieved Lessons
- **HT-ht02-h01**: When condition a is true, Songting Hotel is selected.
- **HT-ht02-h14**: When condition b is true (train arrival) and a is false, Hechuan Hotel is selected.
- **HT-ht02-h18**: When condition c is true (3+ nights), Hechuan Hotel is selected.

## Execution Checklist
1. **Evaluate condition a**:
   - Meeting starts at 08:20 (before 09:00) → **True**. Reuse `select-songting-for-meeting-before-0900` to select Songting Hotel.
   - If false, proceed to check condition b.
2. **Evaluate condition b**:
   - Arrival by train → **True**. If condition a is false, select Hechuan Hotel.
3. **Evaluate condition c**:
   - 5 consecutive nights → **True**. Select Hechuan Hotel.
4. **Default**:
   - If all conditions are false, select Qinglan Hotel.

## Cautions
- Conditions are evaluated in strict order (a → b → c → default). Ensure the first true condition is applied.
- Confirm arrival timing (23:10 on check-in date satisfies condition d).
- Verify that the lead guest's first visit (condition e) and group size (condition f) do not override earlier conditions.
- The lead guest is traveling alone (f is false), but this does not affect condition a or b.