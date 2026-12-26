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

### Ordered Conditions and Labels
1. **If a is true (meeting starts strictly before 09:00 on the morning after check-in):**
   - Select **Songting Hotel** (supported by HT09/H02, HT09/H11) **or** **Yunbo Hotel** (contradicted by HT09/H07, HT09/H17). Conflict unresolved.
2. **If c AND e are true (three consecutive nights AND first visit):**
   - Select **Yunbo Hotel** (supported by HT09/H12, HT09/H19).
3. **If d AND b are true (arrival after 22:00 AND train):**
   - Select **Qinglan Hotel** (supported by HT09/H01).

### Default
- If no conditions are met, select **Hechuan Hotel** (supported by HT09/H18, HT09/H20).

### Key Observations
- **HT09/H02 and HT09/H11** confirm **a → Songting Hotel**.
- **HT09/H07 and HT09/H17** contradict this, showing **a → Yunbo Hotel**.
- **HT09/H01** confirms **d AND b → Qinglan Hotel**.
- **HT09/H12 and HT09/H19** confirm **c AND e → Yunbo Hotel**.
- **HT09/H20** confirms **d → Hechuan Hotel** when b is false.
- **HT09/H04 and HT09/H09** show **d AND e → Hechuan Hotel** (not Qinglan/Yunbo).
