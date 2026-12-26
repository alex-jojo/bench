# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict order: a (meeting time) → b (intercity transport) → c (nights) → default. Select the hotel mapped to the first true condition.
2. For condition a: Confirm the meeting starts strictly before 09:00 on the morning after check-in (e.g., 08:30 is true, 09:00 is false).
3. For condition b: Verify transport type. Only trains (high-speed or conventional) qualify; buses, flights, and cars do not.
4. For condition c: Check booking duration ≥3 consecutive nights.
5. For default: Use if a, b, c are all false.
6. Document each condition evaluation with trip facts (e.g., 'Condition d: 23:10 arrival ≥22:00 → true').
7. Maintain a clear mapping between conditions and hotels (e.g., condition a → Songting Hotel, d AND b → Hechuan Hotel) as defined by the task rules.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Cross-check booking duration against policy requirements (minimum 3 nights for condition c)
- Precisely compare arrival times to 22:00 cutoff (e.g., 23:10 satisfies condition d)
- Confirm transportation type for final intercity leg (car = condition b false, train = true)
- Always verify explicit trip details (e.g., 'traveling alone') before applying conditions
- Evaluate conditions in strict order: a → b → c → default
- Document each condition evaluation with relevant facts (e.g., 'Condition d: 23:10 arrival ≥22:00 → true')
- Key temporal checks: arrival at 22:30 on check-in date → satisfies condition d; arrival at 00:20 next day → satisfies condition d
- Transport classification: high-speed train → satisfies condition b; bus/flight/car → does not satisfy condition b
- For condition f: explicitly verify if at least two people are traveling (including lead guest). A statement like 'traveling alone' negates f.
- Prioritize consecutive-night conditions (c) for multi-day stays
- Late-night arrivals (d) combined with train travel (b) strongly indicate 'Yunbo Hotel' selection
- Condition mappings: (d AND b) → Hechuan Hotel; (a OR c) → Yunbo Hotel; (e AND f) → Songting Hotel; default → Qinglan Hotel

## References
Consult a linked note when its description applies to the trip.

[Condition Definitions](references/conditions.md) - Detailed definitions of evaluation conditions (a-f) and their hotel mappings
[Condition Evaluation Examples](references/condition-evaluation.md) - Detailed examples of how to apply conditions c, d, and b with real-world trip scenarios.
[Condition Evaluation Checklist](references/condition-checklist.md): Detailed steps for verifying each condition (a-f) against trip facts.
[Condition-to-Hotel Mapping Guide](references/condition-mapping.md) - Explicit links between evaluated conditions and hotel selections.


## File references/condition-checklist.md

---
name: condition-checklist
description: Detailed verification steps for each condition
---
## Condition Verification Workflow

### For Condition a (Meeting Time)
- Extract meeting time from trip details
- Compare to 09:00 on the morning after check-in date:
  - If meeting starts before 09:00 → a=true
  - If meeting starts at/after 09:00 → a=false

### For Condition b (Transport Type)
- Identify final intercity transport method
- Trains (high-speed or conventional) → b=true
- Buses, flights, or cars → b=false

### For Condition c (Nights)
- Count consecutive nights in booking
- ≥3 nights → c=true
- <3 nights → c=false

### For Condition d (Arrival Time)
- Extract arrival date/time from trip details
- Compare to 22:00 on check-in date:
  - If arrival is before 22:00 → d=false
  - If arrival is at/after 22:00 → d=true

### For Condition f (Trip Size)
- Look for explicit statements about number of travelers
- 'Traveling alone' → f=false
- 'Two people' or 'Team of 3' → f=true

### Default Condition Logic
- If conditions a, b, c are all false:
  - Use the default hotel selection
  - Do not apply other conditions (d, e, f) to override this

## File references/condition-evaluation.md

## Condition Evaluation Examples

### Example 1: Condition c Failure
Trip duration: 2 nights → Condition c is false. Skip any hotel options requiring condition c.

### Example 2: Condition d Success
Arrival time: 23:10 on check-in date → Condition d is true. Prioritize hotels mapped to condition d.

### Example 3: Condition b False
Transportation: Car → Condition b is false. Do not use condition b for hotel selection.

### Example 4: Condition a Success
Meeting starts at 08:30 on the morning after check-in → Condition a is true. Select the hotel mapped to condition a.

## File references/condition-mapping.md

```markdown
# Condition-to-Hotel Mapping

## Condition 1: (d AND b)
- **True**: Select **Hechuan Hotel**
  *Arrival after 22:00 AND train as final leg*

## Condition 2: (a OR c)
- **True**: Select **Yunbo Hotel**
  *Meeting before 09:00 next morning OR 3+ consecutive nights*

## Condition 3: (e AND f)
- **True**: Select **Songting Hotel**
  *First visit to city AND 2+ people on trip*

## Default:
- **Qinglan Hotel** (when all conditions are false)
```

## File references/conditions.md

```markdown
# Condition Definitions

## Evaluation Logic
Each instance has three ordered conditions (from six possible facts) and a default. Evaluate in sequence:

### Condition 1 (a)
Meeting starts strictly before 09:00 on the morning after check-in date (e.g., 08:59 is true)

### Condition 2 (b)
Use lead guest's final intercity train leg (true for trains, false for buses/flights/cars)

### Condition 3 (c)
Booking covers at least three consecutive nights

## Hotel Mappings
- Condition 1 (a) → Songting Hotel
- Condition 2 (b) → Yunbo Hotel
- Condition 3 (c) → Hechuan Hotel
- Default → Qinglan Hotel
```

