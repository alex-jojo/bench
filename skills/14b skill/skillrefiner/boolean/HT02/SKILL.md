---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
- If (b AND c) is true, select Hechuan Hotel.
- If (a AND c) is true, select Qinglan Hotel.
- If (e AND f) is true, select Hechuan Hotel.
- Default to Songting Hotel if none of the above conditions are met.

## Key Observations
- HT02/H09 (a=true, c=false, e=true, f=true) → Hechuan Hotel (condition 3 applies)
- HT02/H13 (a=true, c=false, e=true, f=false) → Songting Hotel (default)
- HT02/H15 (e=true, f=true) → Hechuan Hotel (condition 3)
- HT02/H10 (b=true, c=true) → Hechuan Hotel (condition 1)
- HT02/H01 (a=true, c=true) → Qinglan Hotel (condition 2)
- HT02/H17 (b=true, c=true) → Hechuan Hotel (condition 1, correct label ≠ Songting)
- HT02/H02 (a=true, c=true) → Qinglan Hotel (condition 2, but submission was incorrect)
- HT02/H16 (a=true, c=true) → Qinglan Hotel (condition 2)
- HT02/H19 (a=true, c=true) → Qinglan Hotel (condition 2)
- HT02/H20 (a=true, e=true, f=true) → Songting Hotel (condition 2 not met, condition 3 not met, default applies)

## Notes
- The six facts (a-f) are used exactly once across the three conditions: b, c in condition 1; a, c in condition 2; e, f in condition 3.
- Default is Songting Hotel when no conditions are met.
- Condition d (arrival after 22:00) is not explicitly used in any condition, as no historical evidence links it to a specific hotel choice in this instance.