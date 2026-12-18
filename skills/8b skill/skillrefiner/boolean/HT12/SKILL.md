---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
# Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

## Rules
- **Condition a (meeting before 09:00)**: If true, select **Songting Hotel**. This overrides other conditions due to precedence.
- **Condition b (train arrival)**: If true and condition a is false, select **Yunbo Hotel**.
- **Condition c (three consecutive nights)**: If true and conditions a and b are false, select **Hechuan Hotel**.
- **Default**: If conditions a, b, and c are all false, select **Qinglan Hotel**.

## Condition Mapping
- **a** → Songting Hotel (priority 1)
- **b** → Yunbo Hotel (priority 2)
- **c** → Hechuan Hotel (priority 3)
- **Default** → Qinglan Hotel (priority 4)

## Exceptions
- When multiple conditions are true, the first true condition (in order a → b → c) determines the selection.
- Condition a takes precedence over b and c, even if other conditions are also true.
- Condition b and c do not override condition a.

## Key Observations
- **HT12/H01, HT12/H20**: Condition a true → Songting Hotel (correct)
- **HT12/H13**: Condition b true → Yunbo Hotel (correct)
- **HT12/H14**: Condition c true → Hechuan Hotel (correct)
- **HT12/H05**: All conditions false → Qinglan Hotel (correct)
- **HT12/H09**: Condition a true → Songting Hotel (correct, despite conflicting feedback)
