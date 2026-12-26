# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict sequence: (a AND e) → (d AND f) → (b OR c). 2. For condition (a AND e): Verify meeting starts strictly before 09:00 on the morning after check-in AND first visit (e = true). 3. For condition (d AND f): Compare arrival time to 22:00 cutoff (arrival ≥22:00 on check-in date) AND group size ≥2 people (f = true). 4. For condition (b OR c): Use train as final intercity leg (b = true) OR 3+ consecutive nights (c = true). 5. Stop at first true condition; apply default if all false. 6. Explicitly verify: - Traveler count (f) for group-dependent conditions. - Transport type for b. - Arrival time crossing midnight as part of check-in date.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Critical Evaluation Rules
- **Condition Order**: Always evaluate **(a AND e) → (d AND f) → (b OR c)** sequentially, using the first true condition to select the hotel.
- **Travel Mode for b**: Only trains (high-speed or conventional) satisfy condition b; buses, flights, and cars do not.
- **Arrival Time for d**: Compare arrival time to 22:00 on check-in date using military time (e.g., 23:10 = true, 21:59 = false).
- **Consecutive Nights for c**: Confirm 3+ consecutive nights explicitly stated in the itinerary.
- **Fact Verification Checklist**:
   - [ ] Validate meeting time for a (strictly before 09:00 the day after check-in)
   - [ ] Confirm travel mode for b (train = true, others = false)
   - [ ] Verify arrival time for d (≥22:00 on check-in date)
   - [ ] Confirm 3+ nights for c
   - [ ] Check first visit (e) and group size (f) if required by conditions

**Success Patterns**:
- **H01**: (a AND e AND f) → Yunbo Hotel
- **H05**: (e AND d AND f) → Songting Hotel
- **H12**: (e AND b) → Yunbo Hotel
- **H18**: (c) → Hechuan Hotel
- **H19**: (e AND c) → Yunbo Hotel
- **H20**: (d) → Hechuan Hotel

## References
Consult a linked note when its description applies to the trip.

[condition-mapping.md](references/condition-mapping.md): Predefined mapping of condition outcomes to hotel options.
[references/time-cutoff.md](references/time-cutoff.md): Precise arrival time evaluation guidelines.


## File references/condition-mapping.md

```markdown
# Condition-to-Hotel Mapping

This table defines which hotel corresponds to each condition outcome:

| Condition | Hotel         |
|----------|---------------|
| (a AND e) | Yunbo Hotel   |
| (d AND f) | Songting Hotel|
| (b OR c)  | Hechuan Hotel |
| Default   | Qinglan Hotel |
```

## File references/time-cutoff.md

```markdown
# Arrival Time Cutoff Guidelines

- **22:00 on check-in date**: Arrival at or after this time satisfies condition d.
- **Examples**: 22:00 = true, 23:10 = true, 21:59 = false, 00:20 (next day) = true.
- **Military time format**: Use 24-hour notation for accurate comparisons.
```

