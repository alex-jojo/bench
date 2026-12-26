# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in order (a → b → c → d). Select first true condition; use default if all false.
2. For condition a: Confirm meeting time < 09:00 on morning after check-in.
3. For condition b: Select Yunbo Hotel if final intercity leg is a train; else, proceed.
4. For condition c: Choose Hechuan Hotel if booking covers ≥3 nights.
5. For condition d: Select Qinglan Hotel if arrival ≥22:00 on check-in date.
6. For default: Use Songting Hotel if no conditions apply, ensuring d, e, f are verified.

## Company Evidence
Use the observations recorded for this company to guide the choice.

a = Meeting starts before 09:00 on day after check-in
b = Final intercity leg is train
c = Booking covers 3+ nights
d = Arrival at or after 22:00 on check-in date
e = First visit to destination
f = At least 2 people on trip
Evaluate conditions in order: a (meeting time), b (transport type), c (nights), d (arrival time), e (first visit), f (group size). For a: meeting starts before 09:00 on day after check-in. For b: train travel (not bus/flight/car). For c: at least 3 nights. For d: arrival at or after 22:00 check-in date. For e: lead guest's first visit. For f: at least 2 people. Prioritize the lead guest's final intercity leg: if train, apply condition b immediately.

## References
Consult a linked note when its description applies to the trip.

- [Condition Evaluation](references/condition-evaluation.md)
- [Intercity Legs](references/intercity-legs.md)


## File references/condition-evaluation.md

## Condition Evaluation

1. **Condition c (Three-night stay):** Confirm the booking covers at least three consecutive nights. This is a quantitative criterion and should be checked first.
2. **Condition d (Arrival time):** Compare the hotel arrival time with 22:00 on the check-in date. Arrival at or after 22:00 satisfies this.
3. **Condition b (Transportation):** Use the lead guest's final intercity leg (train) to determine eligibility. Flights, buses, or cars invalidate this.
4. **Default:** Use the default option if none of the conditions apply.

## File references/intercity-legs.md

## Intercity Leg Rules

- Condition b applies only if the lead guest's final intercity leg is a train (not bus, flight, or car).
- For non-train transportation, condition b is false and the process proceeds to the next condition.

