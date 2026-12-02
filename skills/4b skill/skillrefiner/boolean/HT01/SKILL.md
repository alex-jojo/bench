name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Condition Logic
1. Check condition a (meeting time) first. If true, select hotel based on meeting requirements.
2. If a is false, check condition b (train arrival). If true, prioritize train-related hotel criteria.
3. If b is false, check condition c (consecutive nights). If true, select hotel based on stay duration.
4. If c is false, check condition d (arrival after 22:00). If true, override condition a and select hotel based on arrival time.
5. If d is false, check condition e (first visit). If true, select hotel based on first-time criteria.
6. If all previous conditions are false, default to Qinglan Hotel.

### Overrides
- When condition d (arrival after 22:00) is true, it overrides condition a (meeting time) regardless of meeting time validity.
- When condition b (train arrival) is true, hotel selection must prioritize train-related criteria over other conditions.