# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on the company's condition evaluation logic for business trips.

## Possible Strategies
Evaluate conditions a-f in strict order (a → b → c → d → e → f). Select the hotel mapped to the first true condition. If all are false, use the default.

## Retrieved Lessons
- HT-ht03-h08: Maps e (first visit) and b (train) to Songting Hotel.
- HT-ht03-h10: Maps e (first visit) and d (late arrival) to Songting Hotel.
- HT-ht03-h20: Maps b (train), c (three nights), and d (late arrival) to Yunbo Hotel.
- HT-ht03-h12: Maps c (three nights) and d (late arrival) to Hechuan Hotel.
- condition-evaluation-for-hotel-selection: Evaluates conditions in order a → b → c → d → e → f.

## Execution Checklist
1. Parse trip details for condition values:
   - a: Meeting starts before 09:00 on morning after check-in
   - b: Final intercity leg is a train
   - c: Booking covers ≥3 consecutive nights
   - d: Arrival ≥22:00 on check-in date
   - e: First visit to destination
   - f: ≥2 people on trip

2. Evaluate conditions in strict order:
   - If a is true → select mapped hotel
   - Else if b is true → select mapped hotel
   - Else if c is true → select mapped hotel
   - Else if d is true → select mapped hotel
   - Else if e is true → select mapped hotel
   - Else if f is true → select mapped hotel
   - Else → use default hotel

3. Map first true condition to hotel:
   - a: [Unknown mapping, likely default]
   - b: Songting Hotel (if e is also true)
   - c: Hechuan Hotel (if d is also true)
   - d: Yunbo Hotel
   - e: Songting Hotel (if d is also true)
   - f: [Unknown mapping, likely default]

4. Use default hotel (Qinglan Hotel) if no conditions are true.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Default hotel is only used when all conditions are false.
- Mappings for a and f are not explicitly defined in retrieved skills.
- Ensure arrival times are interpreted in local destination time.
- Verify that conditions are evaluated based on trip details, not assumptions.

Current observations and environment feedback always override this skill.