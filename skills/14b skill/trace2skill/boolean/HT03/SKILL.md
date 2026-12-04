# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict order: Check if (d AND c) is true first. If true, select 'Yunbo Hotel'.
2. If false, check if (e AND f) is true next. If true, select 'Hechuan Hotel'.
3. If false, check if (a OR b) is true. If true, select 'Songting Hotel'.
4. If all false, default to 'Qinglan Hotel'.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Critical Threshold Interpretations
- Treat 22:00 cutoff as inclusive for condition d (arrival at 22:00 is valid)
- Transport mode classification: buses/flights/cars = condition b false; trains = condition b true
- Strict sequential evaluation: stop at first true condition regardless of other facts

### Condition Validation
1. Validate condition a with military time format (HH:MM) comparing meeting time against 09:00
2. For condition b, cross-check transportation type against explicit classification rules
3. For condition c, count consecutive nights in the booking

### Success Patterns
- Late arrival (d = true) + 3-night stay (c = true) → Yunbo Hotel
- First visit (e = true) + group size ≥2 (f = true) → Hechuan Hotel
- Meeting before 09:00 (a = true) OR intercity train (b = true) → Songting Hotel

## References
Consult a linked note when its description applies to the trip.

- [Classification Evidence](references/classification-evidence.md): Detailed examples of condition evaluation patterns
- [Condition-Hotel Mapping](references/condition-mapping.md): Hotel selection based on condition evaluation
- [Success Patterns](references/success-patterns.md): Documented mappings between conditions and hotels from validated cases


## File references/classification-evidence.md

# Classification Evidence
- **Yunbo Hotel**: Late arrival (d = true) + 3-night stay (c = true)
- **Hechuan Hotel**: First visit (e = true) + group size ≥2 (f = true)
- **Songting Hotel**: Meeting before 09:00 (a = true) OR intercity train (b = true)
- **Qinglan Hotel**: Default for all false conditions

## File references/condition-mapping.md

---
name: condition-mapping
description: Hotel selection based on condition evaluation
---

## Condition-to-Hotel Mapping

| Condition | Hotel         |
|----------|---------------|
| (d AND c) | Yunbo Hotel |
| (e AND f) | Hechuan Hotel |
| (a OR b) | Songting Hotel |
| Default   | Qinglan Hotel

## Validation Checklist
1. Confirm arrival time for condition d
2. Verify transportation mode for condition b
3. Count consecutive nights for condition c
4. Check first visit (e) and group size (f)

## File references/success-patterns.md

---
name: success-patterns
description: Documented success mappings between conditions and hotels
---

## Success Patterns

### Pattern 1: d + c → Yunbo Hotel
- Late arrival (d = true) and 3-night stay (c = true) trigger Yunbo Hotel selection.

### Pattern 2: e + f → Hechuan Hotel
- First visit (e = true) and group size ≥2 (f = true) map to Hechuan Hotel.

### Pattern 3: a OR b → Songting Hotel
- Meeting before 09:00 (a = true) OR intercity train (b = true) map to Songting Hotel.

### Pattern 4: Default → Qinglan Hotel
- All conditions false → Qinglan Hotel.

