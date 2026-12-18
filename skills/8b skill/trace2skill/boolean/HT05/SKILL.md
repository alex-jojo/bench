# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Parse timestamps in 24-hour format. 2. Evaluate conditions sequentially: **a (pre-09:00 meeting) → b (train arrival) → c (≥3 nights) → d (≥22:00 arrival)**. 3. For condition b, verify lead guest's final intercity leg type. 4. Select hotel based on first true condition's mapping. 5. If all false, use default (Qinglan Hotel). 6. Confirm trip size (f) explicitly before finalizing.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Definitions
a = Meeting starts strictly before 09:00 (e.g., 08:59 = true; 09:00+ = false)
b = Train arrival (high-speed or conventional train = true; flight/bus/car = false)
c = Booking covers ≥3 consecutive nights
d = Arrival ≥22:00 on check-in date (e.g., 22:00+ = true; 21:59 = false)
e = Lead guest's first visit
f = Trip includes ≥2 people

### Evaluation Logic
Check conditions in order: **a → b → c → d → e → f**. First true condition determines selection; default applies if all false. Train arrivals (b=true) override other conditions. Always confirm trip size (f) before final selection.

## References
Consult a linked note when its description applies to the trip.

- [Condition B Analysis](references/condition-b.md): Detailed guidance on evaluating intercity transport methods for condition b.


## File references/condition-b.md

## Condition B: Intercity Leg Evaluation

**Key Steps**: 
1. Identify lead guest's final intercity transport (flight, train, bus, car). 
2. If train (any type), condition b = true. 
3. For flights/buses/cars, condition b = false. 
4. Ignore local transfers after arrival. 

**Impact**: Affects arrival time cutoff for condition d and may trigger specific hotel requirements.

