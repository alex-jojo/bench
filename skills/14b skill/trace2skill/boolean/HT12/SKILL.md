# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

### Step-by-Step Validation
1. Parse the itinerary for arrival time, meeting time, traveler count, and visit status.
2. Evaluate conditions in order:
   a. Check if a is true (meeting before 09:00). If true, select Songting Hotel.
   b. If a is false, check if b is true (train arrival). If true, select Yunbo Hotel.
   c. If a and b are false, check if c is true (≥3 nights). If true, select Hechuan Hotel.
   d. If all are false, select the default hotel (Qinglan Hotel).
3. For time-sensitive conditions (a and d), explicitly convert times to 24-hour format and compare against cutoffs.
4. Verify condition b by checking if the lead guest's final intercity leg is a train (high-speed or conventional). Flights, buses, and cars are false.
5. Confirm condition f by checking if ≥2 people are traveling (including lead guest).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Critical Evaluation Rules
1. **Condition Order**: Always evaluate conditions a → b → c → default in sequence. Earlier conditions override later ones even if later conditions seem more relevant.
2. **Time Validation**: For condition d, compare arrival time against 22:00 on the check-in date (e.g., 00:20 next day = true). Use military time format for clarity. For condition a, meetings must start strictly before 09:00 on the morning after check-in (e.g., 08:59 is true, 09:00 is false).
3. **Condition-to-Hotel Mappings**:
   - a (meeting before 09:00) → Songting Hotel
   - b (train arrival) → Yunbo Hotel
   - c (≥3 nights) → Hechuan Hotel
   - Default → Qinglan Hotel
4. **Fact Mapping**: Systematically cross-reference all trip details (travelers count, arrival times, visit status) with the six conditions to ensure no constraints are missed.
5. **Traveler Count**: Verify condition f (≥2 travelers) before final selection; if false, exclude options requiring group stays.

Key success patterns:
- H01: Train arrival (b) + 5 nights (c) + pre-09:00 meeting (a) + post-22:00 arrival (d) → Songting Hotel (a+d takes priority)
- H04: Train arrival (b) overrides other conditions → Qinglan Hotel
- H09: 3-night stay (c) + first visit (e) → Hechuan Hotel (even with a=true and d=false)
- H11: Train arrival (b) + 3-night booking (c) → Qinglan Hotel
- Validate all facts (arrival time, transport type, visit status, group size) align with selected condition.

## References
Consult a linked note when its description applies to the trip.

[Condition B Travel Mode Guide](references/condition-b-travel-modes.md): Flights, buses, and cars are false for condition b. Trains (including high-speed) are true.


## File references/condition-b-travel-modes.md

## Condition B Travel Mode Classification

**True (train):** High-speed rail, conventional passenger trains
**False (non-train):** Flights, intercity buses, private cars

Example: A flight arrival → condition b is false. A train arrival → condition b is true.

