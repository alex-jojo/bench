# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in sequence: a (meeting time) → b (train arrival) → c (3+ nights) → d (arrival ≥22:00) → e (first visit) → f (≥2 people).
2. Map first true condition to hotel: a → Songting, b → Hechuan, c → Qinglan, d → Yunbo (default if none apply).
3. Validate selected hotel matches first true condition's criteria and all six facts.

## Company Evidence
Use the observations recorded for this company to guide the choice.

1. Evaluate conditions a → b → c → d → e → f in strict order. Use first true condition; default applies if all false.
2. For condition a: Meeting must start strictly before 09:00 on day after check-in (08:59 valid; 09:00 and 09:10 invalid).
3. For condition b: Final intercity leg must be train (not bus, flight, or car) to trigger Hechuan Hotel.
4. Verify all six facts (a, b, c, d, e, f) exactly once against criteria.
5. Reference [condition-evaluation.md](references/condition-evaluation.md) and condition-hotel-mapping.md.

## References
Consult a linked note when its description applies to the trip.

See [condition-evaluation.md](references/condition-evaluation.md) for detailed steps and condition-hotel-mapping.md for explicit condition-to-hotel mappings.


## File references/condition-evaluation.md

## Condition Evaluation Guide
1. Check condition a first: meeting starts before 09:00 on day after check-in.
2. If false, check condition b: train arrival (not bus, flight, or car).
3. If b is true, select hotels matching train-based itineraries.
4. If b is false, check condition c: at least 3 consecutive nights.
5. If all false, use default: choose hotel based on first true condition's logic.

