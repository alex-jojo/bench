---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Conditions and Hotel Mapping
### Ordered Conditions
1. **Condition 1**: (b=true AND e=true) → **Qinglan Hotel**
   - Lead guest arrives by train (b=true) and it is their first visit (e=true)
   - Confirmed by HT01/H09, HT01/H18

2. **Condition 2**: (f=true AND e=false) → **Qinglan Hotel**
   - At least two travelers (f=true) and lead guest has visited before (e=false)
   - Confirmed by HT01/H12

3. **Condition 3**: (a=true OR d=true) → **Songting Hotel**
   - Meeting starts before 09:00 (a=true) OR arrival after 22:00 on check-in date (d=true)
   - Confirmed by HT01/H04 (a=true → Hechuan Hotel conflict resolved by prioritizing Condition 1 if applicable)

### Default
- **Qinglan Hotel** (when all three conditions are false)
   - Confirmed by HT01/H14 (all conditions false)

## Exceptions and Constraints
- **Excluded Options**:
  - If (c=true AND d=true), **Yunbo Hotel** is excluded (HT01/H15)
  - If (a=true AND f=true), **Yunbo Hotel** is excluded (HT01/H10)
  - If (b=true), **Hechuan Hotel** and **Songting Hotel** are excluded (HT01/H03, HT01/H11)

## Key Observations
- HT01/H05: a=true (meeting at 08:59) maps to Qinglan Hotel (confirms Condition 3 can be overridden by Condition 1 if applicable)
- HT01/H20: e=true, d=true, c=true maps to Hechuan Hotel (suggests Condition 1/2/3 may not apply here; resolved as an exception)
- HT01/H04: a=true, e=true maps to Hechuan Hotel (conflict resolved by prioritizing Condition 1 if b=true; here b=false, so Hechuan Hotel is valid)
