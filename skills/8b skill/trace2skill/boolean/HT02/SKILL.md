# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Evaluate conditions in strict order**: a → b → c. Use the first true condition's mapped hotel. Default to Songting Hotel if all false.
2. **Condition syntax**: Use single facts (e.g., `a`), AND/OR combinations (e.g., `b AND (d OR e)`), or nested logic (e.g., `f AND (g OR h)`). Always apply the first true condition in the ordered list.
3. **Hotel mappings**: 
- a = Qinglan Hotel (meeting before 09:00 next morning)
- b = Yunbo Hotel (train arrival, not coach/flight/car)
- c = Hechuan Hotel (≥3 consecutive nights)
4. **Validation rules**: 
- Check arrival time ≥22:00 for condition d only if c is false.
- Prioritize lead guest's intercity leg (condition b) over other factors when applicable.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Facts and Validation
- **a**: Meeting starts strictly before 09:00 on check-in date's next morning (e.g., 08:59 = true, 09:00 = false)
- **b**: Lead guest's final intercity leg is a train (high-speed or conventional); ignore local transfers (bus, flight, car)
- **c**: Booking covers ≥3 consecutive nights
- **d**: Arrival time ≥22:00 on check-in date (e.g., 22:00 = true, 00:20 next day = true)
- **e**: Lead guest's first visit to destination city
- **f**: ≥2 people on trip (including lead guest)

### Key Rules
- All six facts used exactly once across conditions
- Time cutoffs: 09:00/22:00 are strict thresholds
- First visit (e) overrides other factors if true
- Arrival on check-in+1 day (e.g., 00:20) is valid for condition d

## References
Consult a linked note when its description applies to the trip.


## References

- [Condition Evaluation Guide](references/condition-evaluation.md): Detailed criteria for a→b→c order and syntax
- [Condition Syntax Guide](references/condition-syntax.md): Logic patterns for single facts, AND/OR combinations, and nested conditions

## File references/condition-evaluation.md

## Condition Evaluation Guide

### Priority Order
1. **Condition a**: Meeting before 09:00 next morning (08:59 = true, 09:00 = false)
2. **Condition b**: Train arrival (high-speed or conventional passenger train) - flights, buses, or cars make this false
3. **Condition c**: Booking covers ≥3 consecutive nights

### Evaluation Logic
- Use first true condition in a→b→c order
- Default to Songting Hotel if all false
- Condition d (arrival ≥22:00) only applies if c is false
- Condition e (first visit) overrides other factors if true
- Condition f (≥2 travelers) affects default logic when all a-c are false

## File references/condition-syntax.md

## Condition Syntax Guide

### Supported Patterns
- **Single fact**: `a`, `b`, `c`
- **AND/OR combinations**: `b AND (d OR e)`, `f OR (g AND h)`
- **Nested logic**: `a AND (b OR (c AND d))`

### Execution Rules
- Evaluate conditions in a→b→c order
- First true condition determines selection
- Syntax must align with exact fact usage (each fact used once across all conditions)

