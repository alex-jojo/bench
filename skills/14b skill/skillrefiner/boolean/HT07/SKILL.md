---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Conditions and Mappings
### Ordered Conditions
1. **Condition c (three consecutive nights):** If true, select **Yunbo Hotel** (HT07/H07, HT07/H15). This takes precedence over all other conditions.
2. **Condition a (meeting starts before 09:00):** If true, select **Songting Hotel** (HT07/H05, HT07/H08, HT07/H13). Confirmed by HT07/H05 where a was true and Songting was correct, despite conflicting claims in HT07/H03 (resolved via feedback).
3. **Condition d (arrival ≥22:00 on check-in date):** If true, select **Hechuan Hotel** (HT07/H17, HT07/H19). Confirmed by HT07/H17 where d was true and Hechuan was correct, overriding a.
4. **Condition b (train arrival):** If true, select **Songting Hotel** (HT07/H06). Contradicted by HT07/H14 (b true, Hechuan selected), but HT07/H06 supports Songting.

### Default
If none of the above apply, select **Qinglan Hotel** (HT07/H01). Confirmed by HT07/H01 where all conditions were false.

## Key Observations
- **HT07/H15** confirms c → Yunbo Hotel even with d true.
- **HT07/H05** confirms a → Songting Hotel despite HT07/H03's incorrect Hechuan submission.
- **HT07/H17** confirms d → Hechuan Hotel, overriding a.
- **HT07/H14** (b true, Hechuan selected) conflicts with HT07/H06 (b true, Songting selected), unresolved.
- **HT07/H01** confirms default → Qinglan Hotel when all conditions are false.
