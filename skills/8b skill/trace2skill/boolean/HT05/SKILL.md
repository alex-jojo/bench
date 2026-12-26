# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c. Use the first true condition. 2. Map satisfied conditions to hotels using the condition-hotel mapping guide. 3. If all conditions fail, use the default option (Qinglan Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Checklist:
- [ ] Confirm condition a: Meeting starts strictly before 09:00 (08:59 = true, 09:00+ = false)
- [ ] Confirm condition b: Final intercity leg is train-based (high-speed/conventional train = true; bus/flight/car = false)
- [ ] Confirm condition c: Booking covers ≥3 consecutive nights
- [ ] Verify condition d: Arrival time ≥22:00 on check-in date (21:59 = false, 22:00+ = true)
- [ ] Note if this is the lead guest's first visit (condition e)
- [ ] Confirm trip size ≥2 people (condition f)

### Success Patterns
- **Condition a**: Meeting at 08:30 triggers Qinglan Hotel (H02 example).
- **Condition b**: High-speed train arrival requires Yunbo Hotel (H19 example).
- **Condition c**: ≥3-night booking selects Hechuan Hotel (H05 example).
- **Default**: Qinglan Hotel if all conditions fail (H21 example).

## References
Consult a linked note when its description applies to the trip.


## References

- [Condition Evaluation Guide](references/condition-evaluation.md)
- [Condition-Hotel Mapping](references/condition-mapping.md)

## File references/condition-evaluation.md

### Condition Evaluation Guide
**Condition a**: Meeting time must be strictly before 09:00 on the day after check-in (e.g., 08:59 = true, 09:00 = false). Use local time.
**Condition b**: Final intercity leg type: train (high-speed or conventional) = true; bus/flight/car = false.
**Condition c**: Booking must cover ≥3 consecutive nights.
**Condition d**: Arrival time ≥22:00 on check-in date (e.g., 22:00 = true, 21:59 = false). Use local time.
**Condition e**: Lead guest's first visit to destination = true.
**Condition f**: Trip includes ≥2 people = true.

## File references/condition-mapping.md

### Condition-Hotel Mapping
- **Condition a**: Qinglan Hotel
- **Condition b**: Yunbo Hotel
- **Condition c**: Hechuan Hotel
- **Default**: Qinglan Hotel (if all conditions fail)

