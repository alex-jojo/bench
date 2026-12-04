# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings, using structured evaluation logic.

## Possible Strategies
Evaluate conditions a-f in strict order (a → b → c → d → e → f). Select the first true condition's mapped hotel or use the default if all are false.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: Selects Yunbo Hotel when arrival is at or after 22:00 on check-in date (d = true).
- **HT-ht10-h07**: Maps conditions c (three consecutive nights) and e (first visit) to Qinglan Hotel.
- **HT-ht10-h02**: Maps condition a (early meeting) to Songting Hotel.

## Execution Checklist
1. Parse trip facts into condition variables:
   - a: Meeting starts before 09:00 on the day after check-in (true if 08:59, false if 09:00+)
   - b: Lead guest arrives by train (true for train, false for coach/car)
   - c: Booking covers three+ consecutive nights (true if 3+ nights)
   - d: Arrival at or after 22:00 on check-in date (true if 22:00+, false if before)
   - e: Lead guest's first visit to the city (true if first visit, false if not)
   - f: At least two people on trip (true if ≥2 people, false if only lead guest)

2. Evaluate conditions in strict order:
   - If **a is true** (meeting before 09:00), select **Songting Hotel**.
   - If **b is true** (train arrival), select **Yunbo Hotel**.
   - If **c is true** (three+ nights) **and** **e is true** (first visit), select **Qinglan Hotel**.
   - If **d is true** (arrival after 22:00), select **Yunbo Hotel**.
   - If all conditions are false, use the default (**Hechuan Hotel**).

3. Verify:
   - Ensure no condition is evaluated out of order.
   - Confirm each of the six facts is used exactly once across the three conditions.
   - Validate against the allowed labels: ["Songting Hotel", "Yunbo Hotel", "Hechuan Hotel", "Qinglan Hotel"].

## Cautions
- Conditions must be evaluated in the strict order: a → b → c → d → e → f.
- Default hotel (Hechuan Hotel) is only used when all conditions are explicitly false.
- Ensure the lead guest's travel mode (coach vs. train) is correctly classified for condition b.
- Verify that the meeting time (a) is strictly before 09:00 (e.g., 08:59 is true, 09:00 is false).

Current observations and environment feedback always override this skill.