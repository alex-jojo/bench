---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Evaluate conditions in order. Select the first true condition's hotel; use default if all are false.

## Ordered Conditions
1. **c AND d** → Hechuan Hotel (e.g., HT10/H01: 3+ nights + arrival ≥22:00)
2. **d AND b** → Yunbo Hotel (e.g., HT10/H09: arrival ≥22:00 + train)
3. **a AND e** → Yunbo Hotel (e.g., HT10/H18: meeting before 09:00 + first visit)
4. **a** → Qinglan Hotel (e.g., HT10/H04: meeting before 09:00)
5. **e** → Songting Hotel (e.g., HT10/H02: first visit)
6. **Default** → Songting Hotel (e.g., HT10/H20: c+d+b true but no explicit rule applies)

## Key Observations
- HT10/H01 confirms c+d → Hechuan
- HT10/H09 confirms d+b → Yunbo
- HT10/H18 confirms a+e → Yunbo
- HT10/H04 confirms a → Qinglan
- HT10/H02 confirms e → Songting
- HT10/H20 shows default as Songting when no higher condition matches
- HT10/H17 invalidates Qinglan for b true, supporting Yunbo/Hechuan over Qinglan in such cases
- HT10/H07 shows c true → Qinglan (but c+d overrides to Hechuan)
