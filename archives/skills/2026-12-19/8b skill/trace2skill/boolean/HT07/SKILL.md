# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c. Use the first true condition's mapped hotel. 2. For condition a, confirm meetings start strictly before 09:00 on the day after check-in (e.g., 08:59 = true, 09:00 = false). 3. For condition b, validate intercity leg type (train = true; coach/flight/car = false). 4. For condition c, ensure booking covers three consecutive nights. 5. If all conditions false, use default (Songting Hotel). 6. Time thresholds (a and d) are critical for accurate decision-making.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Conditions
a = Meeting before 09:00 next morning
b = Train arrival (not coach/flight/car)
c = Three consecutive nights
d = Arrival after 22:00
f = At least two people
Default = Fourth option

**Evaluation Priority**: Check conditions in this exact order: a → b → c. Use the first true condition's mapped hotel. If all false, apply the default. Each condition maps to unique options: a=Qinglan Hotel, b=Yunbo Hotel, c=Hechuan Hotel, default=Songting Hotel. Always cross-check all facts against their exact definitions before selection.

## References
Consult a linked note when its description applies to the trip.

[Condition Details](references/condition-criteria.md) - Learn how to evaluate each condition's specific criteria, including train vs. flight for b, and arrival time thresholds for d.
[Arrival Time Check](references/arrival-time-check.md) - Detailed guidance for evaluating condition d's 22:00 cutoff.


## File references/arrival-time-check.md

## Arrival Time Check for Condition d
Compare arrival date/time to 22:00 on the scheduled check-in date. If arrival is on the day after check-in, treat it as the same booked night. For example:
- 00:20 on check-in day +1 → satisfies d
- 21:59 on check-in day → does not satisfy d

## File references/condition-criteria.md

## Condition Evaluation Criteria

### Condition a
- **True** if a meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59 is true, 09:00 is false).

### Condition b
- **True** only for train arrivals (high-speed or conventional); false for flights, buses, or cars.

### Condition d
- **True** for arrivals at or after 22:00 on the check-in date (e.g., 22:30 is true, 21:59 is false).

