name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.


### Condition Evaluation Order
1. Check if condition 'a' (meeting starts before 09:00 on check-in day after arrival) is true. If yes, select Qinglan Hotel.
2. If 'a' is false, check condition 'b' (high-speed train arrival). If true, select Songting Hotel.
3. If 'b' is false, check condition 'c' (three consecutive nights). If true, select Yunbo Hotel.
4. If 'c' is false, check condition 'd' (arrival at or after 22:00 on check-in date). If true, select Hechuan Hotel.
5. If all conditions (a, b, c) are false, default to Qinglan Hotel.

### Key Rules
- Always evaluate conditions in strict order (a > b > c > d)
- The first true condition dictates the hotel selection
- Do not assume direct mappings between conditions and hotels without validation
- Default only applies when all three conditions (a, b, c) are explicitly false