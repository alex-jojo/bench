# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions **a → b → c** in strict sequence. Use the first true condition.
2. If all three are false, use the default option (Qinglan Hotel).
3. Map conditions to hotels: 
   - a = Yunbo Hotel (meeting before 09:00)
   - b = Hechuan Hotel (train arrival)
   - c = Songting Hotel (3+ consecutive nights)
4. Validate thresholds: 09:00 cutoff for meetings (08:59 = true), 22:00 cutoff for arrivals (22:00+ = true). Verify group size (≥2 people) before default selection.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Always prioritize **a → b → c** evaluation order. Key patterns:
- **Condition b (train arrival)**: Select Hechuan Hotel when true and other conditions false (confirmed in H06).
- **Condition c (3+ nights)**: Select Yunbo Hotel (validated in H07).
- **Condition a (meeting <09:00)**: Prioritized in successful cases. Verify arrival time cutoffs (22:00 threshold) and group size (≥2 people) for defaults.

## References
Consult a linked note when its description applies to the trip.

[references/condition-evaluation.md](references/condition-evaluation.md): Detailed logic for a→b→c prioritization, arrival time cutoffs, and transport type validation.
[references/condition-mapping.md](references/condition-mapping.md): Explicit hotel selection rules for conditions a, b, and c.


## File references/condition-evaluation.md

## Condition Evaluation Guidelines
- **Strict Order**: Always check a → b → c sequentially. First true condition determines selection.
- **Arrival Time Cutoff**: 22:00 on check-in date is threshold (21:59 = false, 22:00+ = true). Cross-day arrivals (00:20+ next day) count for same booked night.
- **Transport Type**: Train (high-speed/conventional) = b=true; coach/flight/car = b=false.
- **Group Size**: Verify ≥2 people (condition f) before applying default.

## File references/condition-mapping.md

### Hotel Selection Mapping
- **Condition a** (meeting before 09:00): Yunbo Hotel
- **Condition b** (train arrival): Hechuan Hotel
- **Condition c** (3+ nights): Songting Hotel
- **Default**: Qinglan Hotel

### Evaluation Priority
Always apply conditions in order: a → b → c. First true condition overrides others. Verify all conditions against trip details before final selection.

