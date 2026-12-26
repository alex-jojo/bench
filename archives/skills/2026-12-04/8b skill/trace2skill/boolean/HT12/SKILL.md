# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c. Select the first true condition.
2. **Critical checks**: Verify meeting times strictly against 09:00 (e.g., 08:59 = true, 09:00 = false) and arrival times against 22:00 cutoff (e.g., 22:30 = true, 21:59 = false).
3. For condition d, treat arrival on the day after check-in (e.g., 00:20) as occurring after 22:00 of the check-in date.
4. If all conditions false, use default: Check if lead guest's first visit (e) or ≥2 people (f).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Six Facts and Evaluation Rules
a = Meeting before 09:00 next morning
b = Train arrival (not coach/flight/car)
c = Three+ consecutive nights
d = Arrival at/after 22:00 check-in date
e = First visit to city
f = At least two people on trip

Conditions are evaluated in this order: **a → b → c**. The first true condition determines the hotel. If all false, use the default. For condition b, prioritize train-based intercity legs. Always verify arrival times against 22:00 cutoff for d and meeting start times for a.

Failure Memory: Always validate condition a first. A meeting starting at 08:20 satisfies a (true), which must override other conditions. Failure to prioritize a leads to incorrect selections. Double-check arrival time for condition d. Arrival after 22:00 triggers d, which may override earlier conditions. Confirm intercity leg type for condition b (train vs non-train) and count consecutive nights for condition c (minimum 3 nights).

## References
Consult a linked note when its description applies to the trip.


## References

- [Intercity Leg Classification](references/intercity-leg.md): Guidelines for determining condition b based on transport type
- [Condition Evaluation Guide](references/condition-evaluation.md): Sequential logic and prioritization rules

## File references/condition-evaluation.md

## Condition Evaluation Guide
1. **Condition a (Meeting Time)**: Check if meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59 = true, 09:00 = false).
2. **Condition b (Intercity Leg)**: Confirm the lead guest's final intercity leg is a train (not coach/flight/car).
3. **Condition c (Stay Duration)**: Verify the booking includes at least three consecutive nights.
4. **Default**: Apply when all conditions fail, ensuring all six facts are used exactly once.

## File references/intercity-leg.md

## Intercity Leg Classification
Condition b evaluates the lead guest's final intercity leg:
- **b=true** for train travel (high-speed or conventional)
- **b=false** for coach, flight, or car

Always check this first. Local transfers after arrival are ignored.

