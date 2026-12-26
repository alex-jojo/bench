# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a, b, c in order, and using the default if all are false.

## Possible Strategies
Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence. If all are false, use the default logic based on remaining conditions (d, e, f).

## Retrieved Lessons
- **Exclude Songting Hotel** when condition `b` (train arrival) is true (HT-ht08-h01).
- **Exclude Songting Hotel** when condition `a` (meeting before 09:00) is true (HT-ht08-h03).
- **Default to Hechuan Hotel** if all conditions a, b, c are false (ht-ht08-h16).

## Execution Checklist
1. **Check condition a**: Meeting starts at 14:00 (after 09:00) → **false**.
2. **Check condition b**: Final intercity leg is a flight → **false** (train required for true).
3. **Check condition c**: Booking covers one night → **false** (requires three nights).
4. **All conditions a, b, c false**: Use default logic.
5. **Default logic**: Based on remaining facts (d, e, f):
   - **d** (arrival at 20:40 < 22:00) → **false**.
   - **e** (first visit) → **true**.
   - **f** (three travelers) → **true**.
6. **Select default hotel**: Hechuan Hotel (per retrieved skill HT-ht08-h16).

## Cautions
- Assumes correct mapping between conditions and hotel options.
- Requires accurate evaluation of all conditions.
- Default logic (Hechuan Hotel) is used only when a, b, c are false.