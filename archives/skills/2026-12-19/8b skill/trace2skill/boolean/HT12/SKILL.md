---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Extract all six facts (a-f) from the trip itinerary.
2. Evaluate conditions in this exact order: **a** (meeting time < 09:00) → **b** (train arrival) → **c** (≥3 consecutive nights). If any condition is true, select its mapped hotel.
3. If all three are false, evaluate **d** (arrival ≥22:00), **e** (first visit), and **f** (≥2 people) in sequence. Use the first true condition's hotel.
4. If all six facts are false, apply the default option. Always validate arrival time cutoffs (d) and group size (f) for final decision.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation & Fact Mapping
1. **a**: Meeting strictly before 09:00 AM on check-in day's morning (e.g., 08:59 = true, 09:00 = false). Used in condition a.
2. **b**: Train arrival (true for train; false for coach/flight/car). Used in condition b.
3. **c**: Booking covers ≥3 consecutive nights. Used in condition c.
4. **d**: Arrival ≥22:00 on check-in date (true for 22:00+; false for earlier). Used in condition d.
5. **e**: Lead guest's first visit. Used in condition e.
6. **f**: ≥2 people on trip. Used in condition f.

### Evaluation Order
Always evaluate conditions in strict order: **a** → **b** → **c** → **d** → **e** → **f**. First true condition dictates selection; if all false, use default. Verify arrival time against 22:00 cutoff for d and group size for f.

## References
Consult a linked note when its description applies to the trip.
