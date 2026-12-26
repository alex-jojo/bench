---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Ordered Conditions
1. **(a AND c AND d)** → Qinglan Hotel
   - When the meeting starts before 09:00, the booking covers three consecutive nights, and arrival is at or after 22:00 on check-in date.
   - Supported by: HT05/H02 (correct), HT05/H03 (incorrect Qinglan excluded), HT05/H10 (correct with c and d but a false).

2. **(b AND f)** → Yunbo Hotel
   - When the lead guest's final intercity leg is a train and the party includes at least two people.
   - Supported by: HT05/H12 (correct), HT05/H16 (correct with b and d but f false; conflict unresolved).

3. **(b AND d)** → Yunbo Hotel
   - When the lead guest's final intercity leg is a train and arrival is at or after 22:00 on check-in date.
   - Supported by: HT05/H16 (correct), HT05/H07 (incorrect Qinglan excluded).

### Default
Hechuan Hotel
   - Used when all conditions 1–3 are false.
   - Supported by: HT05/H19 (correct with e true), HT05/H05 (correct with b and e), HT05/H11 (correct with a true but conflicting with other clusters).

### Key Observations
- **HT05/H02**: Condition 1 (a, c, d) → Qinglan (correct).
- **HT05/H12**: Condition 2 (b, f) → Yunbo (correct).
- **HT05/H16**: Condition 3 (b, d) → Yunbo (correct; f false but condition 3 applies).
- **HT05/H05**: Condition 3 (b, d) false, condition 2 (b, f) false, e true → Hechuan (correct).
- **HT05/H11**: Condition 1 (a, c, d) false, condition 2 (b, f) false, condition 3 (b, d) false, default Hechuan (correct; conflicts with Cluster 0's a → Hechuan).
- **HT05/H03**: Condition 1 (a, c, d) true → Qinglan (incorrect; excludes Qinglan for a in some cases, unresolved).
- **HT05/H17**: Condition 1 (a, c, d) false, condition 2 (b, f) false, condition 3 (b, d) false → default Hechuan (incorrect; correct is Yunbo, unresolved).