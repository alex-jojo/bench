---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Conditions and Hotel Mapping
Evaluate the following ordered conditions. The first true condition determines the hotel. If none apply, use the default.

### Ordered Conditions
1. **(b AND d) → Yunbo Hotel**
   - Final intercity leg is a train (b = true)
   - Arrival after 22:00 on check-in date (d = true)
   - Confirmed in HT06/H05, HT06/H11, HT06/H19 (when conditions are met, Yunbo is correct)

2. **(a AND e) → Songting Hotel**
   - Meeting starts before 09:00 on the day after check-in (a = true)
   - First visit to the city (e = true)
   - Confirmed in HT06/H03, HT06/H06 (when a and e are true, Songting is correct)

3. **(c AND f) → Hechuan Hotel**
   - At least three consecutive nights (c = true)
   - At least two travelers (f = true)
   - Confirmed in HT06/H07, HT06/H14 (when c and f are true, Hechuan is correct)

### Default
- **Qinglan Hotel**
  - Applied when none of the above conditions are met
  - Confirmed in HT06/H02, HT06/H10, HT06/H17 (when conditions are false, Qinglan is correct)

## Exceptions and Conflicts
- **If (a OR (b AND e)) is true, Songting Hotel is excluded**
  - Confirmed in HT06/H04, HT06/H13 (when a or (b AND e) is true, Songting is incorrect)
- **If (a AND d AND e AND f) is true, Yunbo Hotel is incorrect**
  - Confirmed in HT06/H06, HT06/H19 (when a, d, e, f are true, Yunbo is incorrect; Songting is correct)
- **If (b AND e) is true, Qinglan Hotel is correct**
  - Confirmed in HT06/H15 (when b and e are true, Qinglan is correct)
- **If (b AND f) is true, Qinglan Hotel is correct**
  - Confirmed in HT06/H17 (when b and f are true, Qinglan is correct)

## Key Observations
- **HT06/H06**: a, d, e, f true → Songting is correct (Yunbo was submitted incorrectly)
- **HT06/H04**: b, e true → Qinglan is correct (Songting was submitted incorrectly)
- **HT06/H15**: b, e true → Qinglan is correct (Songting was submitted incorrectly)
- **HT06/H19**: a, d, e, f true → Songting is correct (Yunbo was submitted incorrectly)
