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

## Rules
- **Condition a (meeting before 09:00):** If true, select **Yunbo Hotel** (HT05/H12). This aligns with HT05/H04 (a=true, Yunbo correct) and excludes Qinglan (HT05/H03, HT05/H09). 
- **Condition b (train arrival):** If true, select **Hechuan Hotel** (HT05/H05). This overrides lower-priority conditions and aligns with HT05/H05 (b=true, Hechuan correct) and HT05/H07 (b=true, Hechuan selected). 
- **Condition c (three consecutive nights):** If true, select **Yunbo Hotel** (HT05/H04). This matches HT05/H04 (c=true, Yunbo correct) and excludes Qinglan (HT05/H01). 
- **Default:** If all conditions are false, select **Songting Hotel** (HT05/H19). This aligns with HT05/H19 (default used, Songting correct) and HT05/H17 (default used, Songting correct). 

## Key Observations
- **HT05/H03:** a=true → Qinglan incorrect (excludes Qinglan for a). 
- **HT05/H05:** b=true → Hechuan correct. 
- **HT05/H04:** a, b, c, d, e, f=true → Yunbo correct. 
- **HT05/H19:** default used → Songting correct. 
- **HT05/H01:** c=true → Qinglan incorrect (excludes Qinglan for c). 
