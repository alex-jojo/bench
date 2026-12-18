# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, c in priority order. If all are false, use the default option. Override with Hechuan Hotel if the lead guest's first visit condition (e = true) is met.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in order.
2. If the lead guest's first visit condition (e = true) is met, override the result with Hechuan Hotel.
3. If all conditions are false, use the default option.

## Retrieved Lessons
- **HT-ht08-h17**: If e = true (first visit), select Hechuan Hotel regardless of other conditions.
- **hotel-selection-a**: If a = true (meeting before 09:00), select Songting Hotel.
- **HT-ht08-h01**: If b = true (train arrival), select Qinglan Hotel.
- **HT-ht08-h10**: If c = true (three consecutive nights), select Hechuan Hotel.

## Execution Checklist
1. **Check e = true** (lead guest's first visit):
   - If true, **select Hechuan Hotel** immediately.
2. **Evaluate conditions in priority order**:
   - **Condition a**: Meeting starts strictly before 09:00 on the day after check-in.
     - In this case, the first meeting starts at 08:30 → **a = true**.
     - Select **Songting Hotel**.
   - **Condition b**: Lead guest arrives by train.
     - The planned route includes a high-speed train → **b = true**.
     - Select **Qinglan Hotel**.
   - **Condition c**: Booking covers at least three consecutive nights.
     - The stay is for 3 consecutive nights → **c = true**.
     - Select **Hechuan Hotel**.
3. **Default**: If all conditions (a, b, c) are false, use the default option (not applicable here).

## Cautions
- **Priority order**: Conditions must be evaluated in strict order (a → b → c).
- **Override rule**: If e = true (first visit), **Hechuan Hotel** is selected regardless of other conditions.
- **Arrival time**: Verify arrival time against the 22:00 cutoff for condition d (not applicable here).
- **Intercity transport**: Confirm the type of intercity transport for condition b (train is confirmed here).

Current observations and environment feedback always override this skill.