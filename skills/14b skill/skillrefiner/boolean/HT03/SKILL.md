---
name: hotel-booking
description: Choose a hotel for a company business trip based on strict condition evaluation order.

## Booking Procedure
Evaluate conditions in this strict sequence: a → b → c → d → e → default. Select the first true condition's mapped hotel. If all are false, use default.

## Condition-to-Hotel Mapping
- **a** (meeting before 09:00): Songting Hotel  
- **b** (train as final leg): Yunbo Hotel  
- **c** (≥3 consecutive nights): Hechuan Hotel  
- **d** (arrival ≥22:00): Qinglan Hotel  
- **e** (first visit): Songting Hotel (fallback if a is false)  
- **default**: Qinglan Hotel  

## Company Evidence
Use the above priority order and mappings. Ignore subsequent conditions once a true condition is found.

## References
- Late arrival (d) and first visit (e) together strongly indicate Songting Hotel (Cluster 1).  
- Train arrival (b) exclusively maps to Yunbo Hotel (Cluster 0).  
- Strict sequential evaluation prevents misapplication (Cluster 101).  
- Default is Qinglan Hotel when no conditions apply (Cluster 100).  
