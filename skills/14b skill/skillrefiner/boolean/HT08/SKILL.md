---
name: hotel-booking
description: Choose a hotel for a company business trip based on strict condition evaluation order.

## Booking Procedure
1. Evaluate conditions in this exact sequence: b → a → (c AND f) → (d OR e) → default
2. If any condition is true, select its mapped hotel and stop evaluation
3. Use Company Evidence to verify factual prerequisites for each condition

## Condition-to-Hotel Mappings
- **Condition b** (train arrival): Hechuan Hotel (override all other conditions)
- **Condition a** (early meeting): Songting Hotel
- **(c AND f)** (three-night stay with ≥2 people): Songting Hotel
- **(d OR e)** (late arrival or first visit): Hechuan Hotel
- **Default**: Qinglan Hotel

## References
Consult linked notes only when explicitly required by condition evaluation.