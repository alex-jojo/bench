---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c → default. The first true condition determines the hotel. Time-based conditions (a/d) must be checked first.
2. Verify intercity leg type: condition b is **true only for trains** (high-speed or conventional), **false for flights, buses, or cars**.
3. For condition c, confirm **three consecutive nights** in the booking period.
4. Use the default option if all conditions (a, b, c) are false. Always parse times precisely (e.g., 08:59 = a=true, 22:00 = d=true).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation Checklist
1. **Time thresholds**: 08:59 satisfies a (meeting before 09:00), 22:00 triggers d (arrival at or after cutoff). Next-day arrivals (e.g., 00:20) count as meeting the cutoff.
2. **Intercity leg**: Train = b=true, flight/bus/car = b=false.
3. **Three-night stay**: Check-in dates must span at least three consecutive nights (e.g., 10/1, 10/2, 10/3).
4. **Hotel mapping**: a → Qinglan Hotel, b → Hechuan Hotel, c → Yunbo Hotel, default → Songting Hotel.
5. **Trip parameters**: Confirm e (first visit) and f (≥2 people) as required.

## References
Consult a linked note when its description applies to the trip.

- Condition Evaluation Examples: Syntax rules, common pitfalls, and priority logic for conditions a-f.
