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
- **Condition a (meeting before 09:00)**: If true, select **Hechuan Hotel**. This overrides other conditions.
- **Condition b (train arrival)**: If a is false but b is true, evaluate **condition d (arrival time)**: 
  - If d is true, select **Hechuan Hotel**; 
  - If d is false, select **Songting Hotel**.
- **Condition c (three consecutive nights)**: If a and b are false, and c is true, select **Qinglan Hotel**.
- **Default**: If a, b, c are false, select: 
  - **Songting Hotel** if **e (first visit)** is true and **f (multiple travelers)** is false; 
  - **Hechuan Hotel** if **e** is false and **f** is true.

