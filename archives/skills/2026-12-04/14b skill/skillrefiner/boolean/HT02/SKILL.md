```markdown
---
name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

## Hotel Selection Rules
1. **Priority Order**: Evaluate conditions in this strict sequence: a > c > d > b > e. Stop at the first true condition.
2. **Explicit Mappings**:
   - If condition **a** is true (meeting starts strictly before 09:00 on the morning after check-in), select **Songting Hotel**.
   - If condition **c** is true (booking covers ≥3 consecutive nights) and **e** is true (first visit to destination), select **Yunbo Hotel**.
   - If condition **d** is true (arrival ≥22:00 on check-in date), select **Hechuan Hotel**.
   - If condition **b** is true (train as final intercity leg) and **f** is true (≥2 people on trip), select **Qinglan Hotel**.
3. **Default**: If no conditions are true, select **Qinglan Hotel**.
```