name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Condition Logic
1. Check if condition a (meeting before 09:00) is true. If yes, select hotel based on a.
2. Else, check if condition b (train arrival) is true. If yes, select hotel based on b.
3. Else, check if condition d (arrival at or after 22:00) is true. If yes, select hotel based on d.
4. Else, check if condition c (three consecutive nights) is true. If yes, select hotel based on c.
5. Else, use default hotel selection.