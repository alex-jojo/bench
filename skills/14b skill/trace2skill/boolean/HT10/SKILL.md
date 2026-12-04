# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c → default.
2. For condition a (meeting before 09:00 the day after check-in):
   - True if meeting starts before 09:00 (e.g., 08:30 is valid, 09:00 is false)
3. For condition b (train as final intercity leg):
   - True for trains (high-speed or conventional), false for buses, flights, or cars
4. For condition c (≥3 consecutive nights):
   - Verify booking duration matches
5. If all conditions are false, use the default hotel (Qinglan Hotel)
6. Refer to [Condition-Hotel Mapping](references/condition-mapping.md) for hotel selection

## Company Evidence
Use the observations recorded for this company to guide the choice.

Critical evaluation protocols:
- Arrival time must be ≥22:00 on check-in date for condition d (used in condition c evaluation)
- Distinguish intercity transport modes (trains trigger condition b, others do not)
- Follow strict sequential evaluation: a → b → c → default
- Cross-check trip details against condition criteria (e.g., 'first visit' applies to condition a/e, 'group size' to condition f)
- Use [Condition-Hotel Mapping](references/condition-mapping.md) for systematic selection
- Example: (d AND b) → Yunbo Hotel (arrival after 22:00 + train transport)

## References
Consult a linked note when its description applies to the trip.

[Condition-Hotel Mapping](references/condition-mapping.md): Detailed mapping of conditions to hotel options.
[arrival-first-visit.md](references/arrival-first-visit.md): Examples of how late arrivals and first visits determine hotel selection


## File references/arrival-first-visit.md

---
name: arrival-first-visit
description: How late arrivals and first visits determine hotel options
---

## Key Patterns
**Case 1**: Arrival after 22:00 AND first visit → Qinglan Hotel
**Case 2**: Arrival after 22:00 but not first visit → Hechuan Hotel
**Case 3**: Arrival before 22:00 but first visit → Yunbo Hotel
**Default**: Songting Hotel when none apply

## Validation
Always cross-check with the three-condition evaluation order (a → b → c → default).

## File references/condition-mapping.md

```markdown
# Condition-Hotel Mapping

- **Condition a** (meeting before 09:00) → Songting Hotel
- **Condition b** (train as final leg) → Yunbo Hotel
- **Condition c** (≥3 nights) → Hechuan Hotel
- **Default** → Qinglan Hotel

**Examples**:
- (a AND e) → Qinglan Hotel (early meeting + first visit)
- (d AND b) → Yunbo Hotel (arrival after 22:00 + train)
- (c AND d) → Songting Hotel (≥3 nights + late arrival)
```

