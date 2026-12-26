---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
### Ordered Conditions
1. **(e AND d)** → Qinglan Hotel
   - First visit to the city (e) and arrival after 22:00 on check-in date (d)
2. **(b AND c)** → Songting Hotel
   - Train arrival (b) and at least three consecutive nights (c)
3. **(b)** → Hechuan Hotel
   - Train arrival (b) alone

### Default
- **Yunbo Hotel** (when none of the above conditions are met)

## Key Observations
- **HT04/H02**: (e AND d) → Qinglan Hotel (confirmed)
- **HT04/H03**: (b AND c) → Songting Hotel (confirmed)
- **HT04/H18**: (b) → Hechuan Hotel (confirmed)
- **HT04/H06**: a=true triggers Hechuan Hotel (conflict with Cluster 1, but default applies if conditions not met)
- **HT04/H13**: Default (no conditions met) → Hechuan Hotel (confirms default behavior)
- **HT04/H08**: a=true → Songting Hotel (conflict, but condition 1 takes precedence if met)

## Notes
- Conditions are evaluated in order; the first true condition determines the hotel.
- **a** (meeting before 09:00) is not part of the ordered conditions but may affect other rules not explicitly modeled here.
- **f** (party size) is not used in the ordered conditions but appears in observations (e.g., HT04/H10).