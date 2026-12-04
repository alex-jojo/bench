---
name: hotel-booking
description: Choose a hotel for a company business trip based on ordered conditions.

## Booking Procedure
Evaluate conditions in this strict sequence: a → b → c → d → e → f. Select the hotel corresponding to the first true condition. If all are false, use the default hotel.

## Condition-to-Hotel Mapping
- **Condition a (early meeting)** → Songting Hotel  
- **Condition b (train as final leg)** → Songting Hotel  
- **Condition c (≥3 consecutive nights)** → Hechuan Hotel  
- **Condition d (late arrival ≥22:00)** → Qinglan Hotel  
- **Condition e (first visit to city)** → Yunbo Hotel  
- **Condition f (≥2 travelers)** → Default: Qinglan Hotel  

## Company Evidence
Use the observations recorded for this company to validate condition facts.

## References
Consult a linked note when its description applies to the trip.