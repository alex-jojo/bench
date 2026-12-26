# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict sequence: a → b → c → default. Stop at the first true condition.
2. For time-based conditions:
   - a: Confirm meetings start strictly before 09:00 (e.g., 08:59 is valid; 09:00 is not).
   - d: Verify arrivals at or after 22:00 on check-in date (e.g., 22:00 or 00:20 next day trigger true).
3. For condition b: Explicitly verify travel method (train = true; flight/bus/car = false).
4. Use the first true condition to select the hotel (see [Condition-Hotel Mapping Table](references/condition-mapping.md)).
5. Document each condition's truth value explicitly in the decision process.
6. Parse the trip itinerary for the six facts (a-f) and evaluate conditions in order: a → b → c → default.
7. Select the hotel corresponding to the first true condition; if all are false, use the default hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- **Strict temporal cutoff interpretation**: Always verify arrival time against 22:00 cutoff with exact precision. Any arrival before 22:00 (even by one minute) is false.
- **Transport type classification discipline**: Only trains qualify for condition b. Flights, buses, and cars are explicitly false, even if followed by local transfers.
- **Condition evaluation order discipline**: Systematically evaluate conditions in the specified order (a → b → c → default) and explicitly track true/false status for each.
- **Critical failure H12**: Misapplied condition a (meeting at 08:45 not recognized as true), incorrectly evaluated condition d (arrival at 00:20 not recognized as true), and overlooked condition f (single traveler invalidates f). Always validate time comparisons with precision and verify all six facts against conditions.
- **Six Key Facts**:
  a. Meeting starts strictly before 09:00 the morning after check-in (e.g., 08:59 is true, 09:00 is false)
  b. Use train (not bus/car) for final intercity arrival
  c. Booking includes ≥3 consecutive nights
  d. Arrival time ≥22:00 on check-in date (e.g., 22:00 or 00:20 next day)
  e. Lead guest's first visit to destination
  f. At least 2 people on trip (including lead guest)
- **Success Examples**:
  - H01: a=true, c=true, f=true → Qinglan Hotel
  - H05: a=true, d=true → Qinglan Hotel
  - H09: a=true → Hechuan Hotel
  - H10: b=true, d=true, c=true → Hechuan Hotel
  - H13: a=true, d=true, e=true → Songting Hotel
  - H15: e=true, f=true → Hechuan Hotel
  - H20: e=true, d=true, a=true → Songting Hotel

## References
Consult a linked note when its description applies to the trip.

[Condition-Hotel Mapping Table](references/condition-mapping.md) - Consult when evaluating condition truth values to hotel selection.


## File references/condition-mapping.md

# Condition-to-Hotel Mapping

Each true condition maps to a specific hotel:
- Condition a true → Songting Hotel
- Condition b true → Yunbo Hotel
- Condition c true → Hechuan Hotel
- Default (all false) → Qinglan Hotel

Note: Evaluate conditions in order a → b → c → default and select the first true mapping.

