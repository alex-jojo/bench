# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
### Condition Evaluation Workflow
Evaluate conditions in strict order: **a → b → c → default**. Stop at the first true condition.
1. **a**: Check if meeting starts strictly before 09:00 next morning.
2. **b**: Validate lead guest's final intercity leg is a train (high-speed/conventional) to trigger true.
3. **c**: Confirm ≥3 consecutive nights booked.
4. If all false, use default hotel.

### Validation Steps
- Cross-validate time-sensitive conditions (a, d) against explicit itinerary timestamps.
- Use exact arrival/meeting times (no rounding).
- For b: Only trains (high-speed/conventional) qualify.
- For f: Confirm ≥2 travelers before applying dependent conditions.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition-to-Hotel Mapping
- **Condition a true** → Qinglan Hotel
- **Condition b true** → Yunbo Hotel
- **Condition c true** → Hechuan Hotel
- **Default** → Songting Hotel

### Fact-to-Condition Mapping
- Meeting time → a
- Arrival time → d
- First visit status → e
- Travel mode → b
- Nights booked → c
- Group size → f

### Priority Rules
- Evaluate conditions in strict sequence (a → b → c → default), stopping at the first true condition.
- Validate temporal comparisons against exact cutoffs (22:00 for d, 09:00 for a).
- Differentiate transport modes: trains qualify for b, flights/buses/cars do not.

### Example Failures
- H11: Arrival at 20:30 (d=false), high-speed train (b=true) misclassified. Always cross-check:
  - 20:30 → d=false
  - Train → b=true
- H05: Prioritize condition evaluation order (c > b > a) when selecting hotels.
- H12: When f (group size) is true and other conditions are false, use default (Songting Hotel).

## References
Consult a linked note when its description applies to the trip.

[Condition Evaluation Order](references/condition-hierarchy.md) - Detailed explanation of sequential condition checks and examples
[Condition Mapping Guide](references/condition-mapping.md) - Hotel assignments for conditions a-f
[Transport Type Classification](references/transport-classification.md) - Definitions for condition b evaluation


## Condition Definitions

a = Meeting starts strictly before 09:00 on the morning after check-in date.
b = Final intercity leg is a train (high-speed or conventional passenger train).
c = Booking covers ≥3 consecutive nights.
d = Arrival ≥22:00 on check-in date (or same night after midnight).
e = Lead guest's first visit to destination.
f = ≥2 people on trip (including lead guest).

## File references/condition-hierarchy.md

## Condition Evaluation Order

Evaluate conditions in this strict sequence:
1. **a** - Check if meeting starts before 09:00 next morning
2. **b** - Verify lead guest's final intercity leg (train = true, flight/bus/car = false)
3. **c** - Confirm ≥3 consecutive nights

If none are true, use the default hotel (Songting Hotel). Example: If a is true, ignore b and c. If a is false but b is true, use b's mapped hotel (Yunbo Hotel).

## File references/condition-mapping.md

```markdown
# Condition Mapping Guide

## Condition Definitions

a. Meeting starts before 09:00 on morning after check-in
b. Final intercity leg is train (not bus/car/flight)
c. Booking covers ≥3 consecutive nights
d. Arrival ≥22:00 on check-in date
e. First visit to destination
f. ≥2 people on trip

## Hotel Mapping

- **Qinglan Hotel**: Condition a (early meeting)
- **Yunbo Hotel**: Condition b (train arrival)
- **Hechuan Hotel**: Condition c (≥3 nights)
- **Songting Hotel**: Default (all conditions false)
```

## File references/transport-classification.md

## Transport Type Classification for Condition b

**Trigger condition b (true):**
- High-speed rail
- Conventional passenger trains
- Intercity rail services

**Do not trigger condition b (false):**
- Air flights
- Bus services
- Car rentals
- Local transit (metro, taxi, etc.)

**Key example:** A high-speed train from Shanghai to Beijing triggers condition b, while a flight from Beijing to Guangzhou does not.

