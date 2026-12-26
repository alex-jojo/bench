# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict sequence: Condition 1 (a AND c), then Condition 2 (d OR e), then Condition 3 (f AND NOT b). Use the first true condition.
2. For time-based conditions (a and d), use the defined cutoffs:
   - Condition a: Meeting starts strictly before 09:00 (e.g., 08:30 is true, 09:00 is false)
   - Condition d: Arrival at or after 22:00 on check-in date (e.g., 22:00 is true, 21:59 is false)
3. For condition b: trains (high-speed or conventional) = true, flights/buses/cars = false.
4. If all conditions are false, apply the default hotel (Qinglan Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

Always validate hotel selection against the first applicable condition in sequence:
- Break down each condition into its factual components (a-f)
- Confirm truth values for all facts before combining them
- Use [Condition-Hotel Mapping](references/condition-mapping.md) to select the correct hotel
- Cross-reference with [time-cutoffs.md](references/time-cutoffs.md) and [condition-checklist.md](references/condition-checklist.md) for precise rules

## References
Consult a linked note when its description applies to the trip.

- [Condition-Hotel Mapping](references/condition-mapping.md): Maps evaluated conditions to hotel options
- [time-cutoffs.md](references/time-cutoffs.md): Time-based condition thresholds
- [condition-checklist.md](references/condition-checklist.md): Transportation type classification and time cutoff examples


## File references/condition-checklist.md

---
name: condition-checklist
description: Detailed examples for evaluating hotel selection conditions
---

## Transportation Type Classification
- ✅ Trains (high-speed or conventional passenger) → condition b = true
- ❌ Flights, buses, cars → condition b = false

## Time Cutoff Examples
- 21:59 on check-in date → condition d = false
- 22:00 on check-in date → condition d = true
- 00:20 on check-in date+1 → condition d = true

## Evaluation Sequence
1. Check condition 1: a AND c
2. If false, check condition 2: d OR e
3. If false, check condition 3: f AND NOT b
4. If all false, use default hotel (Qinglan Hotel)

## File references/condition-mapping.md

---
name: condition-mapping
description: Maps evaluated conditions to hotel options
---

## Condition-to-Hotel Mapping Table

| Condition Match | Hotel Assignment |
|-----------------|------------------|
| (a AND c) true  | Songting Hotel   |
| (d OR e) true   | Yunbo Hotel      |
| (f AND NOT b) true | Hechuan Hotel |
| Default         | Qinglan Hotel    |

**Validation Notes**:
- Always evaluate conditions in the specified order
- Time comparisons must use 22:00 as the strict cutoff
- Use this table only after confirming condition truth values

## File references/time-cutoffs.md

---
name: time-cutoffs
description: Time-based condition thresholds for hotel selection
---

## Time Threshold Reference

### Condition a (Meeting Time)
- **True**: Meeting starts **strictly before 09:00** on the morning after check-in
- **Examples**:
  - ✅ 08:30 (valid)
  - ❌ 09:00 (invalid)
  - ❌ 09:10 (invalid)

### Condition d (Arrival Time)
- **True**: Arrival at or after **22:00** on the check-in date
- **Examples**:
  - ✅ 22:00 (valid)
  - ✅ 00:20 next day (valid)
  - ❌ 21:59 (invalid)
  - ❌ 20:30 (invalid)

