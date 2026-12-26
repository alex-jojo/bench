# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: **a → b → c**. Use the first true condition's mapped hotel.
2. **Condition a**: Meeting strictly before 09:00 (e.g., 08:59 = true; 09:00 = false) on check-in day.
3. **Condition b**: True only for train/ferry arrivals (high-speed/conventional); false for flight/bus/car. Check lead guest's final intercity leg.
4. **Condition c**: Confirm at least three consecutive booked nights.
5. **Default**: If all false, select based on feedback patterns (e.g., Songting Hotel for first visit, Qinglan Hotel for group size ≥2).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Success Patterns
- **Condition a**: 08:59 meeting → Yunbo Hotel; 08:30 meeting → Songting Hotel.
- **Condition b**: Train arrival at 22:00+ → Qinglan Hotel; car arrival at 21:59 → default.
- **Condition c**: 3+ nights booked → Hechuan Hotel.
- **Default**: Songting Hotel (first visit, single traveler); Qinglan Hotel (group size ≥2).

### Feedback Semantics
Correct feedback confirms selection; incorrect feedback excludes only the submitted hotel.

### Condition Syntax
Use one positive fact, two/three facts with AND/OR, or nested logic (X AND (Y OR Z)). Check conditions strictly in order.

## References
Consult a linked note when its description applies to the trip.

[Condition Hierarchy Guide](references/condition-hierarchy.md) — Detailed rules for applying conditions a, b, c and the default.
[Intercity Travel Classification](references/intercity-travel.md) — Distinguish train/ferry (fact b=true) from flight/bus/car (fact b=false).


## File references/condition-hierarchy.md

## Condition Hierarchy Guide

**Evaluation Order**: a → b → c. First true condition determines outcome.

**Time Cutoffs**:
- Condition a: Meeting strictly before 09:00 (e.g., 08:59 = true).
- Condition d: Arrival at/after 22:00 on check-in date (e.g., 22:00 or 00:20 next day = true).

**Fact Validation**:
- Always cross-check all six facts (a-f) against itinerary.
- Group size (f) must be explicitly verified (e.g., lead guest's name as reference).

## File references/intercity-travel.md

## Intercity Travel Classification

**Fact b = true** for:
- Train (conventional or high-speed)
- Ferry

**Fact b = false** for:
- Flight
- Bus
- Car

Example: Train arrival at 21:15 triggers fact b = true, overriding other conditions.

