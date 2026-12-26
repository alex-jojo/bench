# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Parse the trip itinerary to extract all six facts (a-f) using a checklist.
2. Evaluate conditions in strict order: (a AND e) → (b AND c) → (d AND f). Apply the first true condition's hotel mapping; use default if all false.
3. For time comparisons, strictly apply thresholds (e.g., 08:59 = true for a, 22:00 = true for d).
4. Validate transport type for condition b: trains (high-speed/conventional) = true; buses/flights/cars = false.
5. Document each condition's truth state sequentially to enforce the 'first true' rule.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Definitions
- **a**: Meeting starts strictly before 09:00 (e.g., 08:59 = true, 09:00 = false)
- **b**: Lead guest arrived by train (high-speed/conventional); false for bus, flight, or car
- **c**: Booking covers ≥3 consecutive nights
- **d**: Arrival ≥22:00 on check-in date (e.g., 22:00 or 00:20 next day = true)
- **e**: Lead guest's first visit to destination
- **f**: ≥2 people on trip (including lead guest)

- **Key Condition Mappings**:
  - (a AND e) → Songting Hotel
  - (b AND c) → Yunbo Hotel
  - (d AND f) → Hechuan Hotel
  - Default → Qinglan Hotel

- **Examples**:
  - H08: (a AND e) triggered Songting Hotel
  - H03: (b AND c) triggered Yunbo Hotel
  - H18: (d AND f) triggered Hechuan Hotel
  - H13: All false → Qinglan Hotel (default)

- **Evaluation Priority**: Always check (a AND e) → (b AND c) → (d AND f) in sequence. All six facts (a-f) are used exactly once across conditions.

## References
Consult a linked note when its description applies to the trip.

[Condition Evaluation Guide](references/conditions.md) - Detailed rules for each condition
[Condition-to-Hotel Mapping](references/condition-mapping.md) - Systematic hotel selection based on evaluated conditions


## File references/condition-mapping.md

```markdown
# Condition-to-Hotel Mapping

- **Condition (a AND e)**: Meeting starts before 09:00 AND first visit → **Songting Hotel**
- **Condition (b AND c)**: Train arrival AND ≥3 nights → **Yunbo Hotel**
- **Condition (d AND f)**: Late arrival (≥22:00) AND group travel → **Hechuan Hotel**
- **Default**: All false → **Qinglan Hotel**

**Evaluation Order**: (a AND e) → (b AND c) → (d AND f). The first true condition determines selection. All six facts (a-f) are used exactly once across conditions.
```

## File references/conditions.md

```markdown
# Condition Evaluation Guide

## a - Early Meeting
Meeting starts before 09:00 on check-in morning (e.g., 08:20 = true, 09:00 = false)

## b - Train Transport
Final intercity leg is a train (high-speed or conventional); false for bus, flight, or car

## c - 3+ Nights
Booking covers ≥3 consecutive nights

## d - Late Arrival
Arrival at or after 22:00 on check-in date (e.g., 22:00 or 00:20 next day = true)

## e - First Visit
Lead guest's first trip to destination city

## f - Group Travel
≥2 people on trip (including lead guest)
```

