# Hotel Selection Conditional Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel based on the company's travel policy by evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply the default selection.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in.
2. **If a is false**, evaluate condition b: Check if the lead guest's final intercity leg is a train (high-speed or conventional).
3. **If b is false**, evaluate condition c: Check if the booking covers at least three consecutive nights.
4. **If all conditions are false**, apply the default hotel selection.

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Conditions must be evaluated in strict sequence (a → b → c). The first true condition determines the hotel.
- **HT-ht04-h05**: When condition d (arrival after 22:00) and b (train) are true, the correct hotel is Qinglan Hotel (not Hechuan).
- **HT-ht04-h14**: When condition b (train) is true, Hechuan Hotel is incorrect. The correct hotel must be determined from the remaining options.
- **HT-ht04-h12**: When all conditions are false, the default hotel is applied, but its exact mapping is unclear.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date, arrival time, meeting time, travel method, stay duration, and visit history.
2. **Evaluate condition a**:
   - Meeting starts before 09:00 on the morning after check-in. In this case, the meeting is at 14:00 → **a is false**.
3. **Evaluate condition b**:
   - Final intercity leg is a train (high-speed train is valid). The lead guest traveled by high-speed train → **b is true**.
4. **Map condition b to hotel**:
   - From retrieved skills, when b is true, Hechuan Hotel is incorrect. The correct hotel is **Qinglan Hotel** (based on HT-ht04-h05).
5. **If b is false**, evaluate condition c (stay ≥ 3 nights). This case has 1 night → **c is false**.
6. **Default selection**:
   - Only applied if all conditions (a, b, c) are false. This case uses condition b → **no need for default**.

## Cautions
- **Strict condition order**: Always evaluate a → b → c in sequence. Skipping or reordering may lead to incorrect selections.
- **Train definition**: Only high-speed or conventional trains qualify for condition b. Local transfers (e.g., metro) are ignored.
- **Arrival time comparison**: Use local time for arrival and meeting times. For example, 00:20 on the next day is after 22:00 on the check-in date → **d is true**, but this is not part of the evaluated conditions in this instance.
- **Default ambiguity**: If all conditions are false, the default hotel is unclear. Avoid assuming it is Hechuan Hotel without explicit mapping.

Current observations and environment feedback always override this skill.