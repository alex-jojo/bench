# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on the company's travel policy conditions (a-f) and the lead guest's itinerary.

## Possible Strategies
Evaluate three ordered conditions derived from itinerary facts (arrival time, meeting schedule, nights, first visit status, etc.) against hotel-specific rules. Use the first true condition to select the hotel; use the default if no conditions are met.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps arrival time ≥22:00 on check-in date to Yunbo Hotel.
- **HT-ht10-h19**: Evaluates condition d and fallback logic for combined conditions.
- **HT-HT10-H01 - Condition-A-Hechuan-Hotel-Selector**: Maps early meeting (a) to Hechuan Hotel.
- **HT-ht10-h10**: Maps (a AND b AND c) to Qinglan Hotel.

## Execution Checklist
1. Parse itinerary details to identify relevant facts:
   - Arrival time: 19:30 on check-in date (d = false)
   - Meeting time: 09:30 on day after check-in (a = false)
   - Stay duration: 3 consecutive nights (c = true)
   - First visit: true (e = true)
   - Travel mode: flight (b = false)
   - Travelers: only lead guest (f = false)

2. Evaluate conditions in order:
   - **Condition d** (arrival ≥22:00): false (arrival at 19:30)
   - **Condition a** (meeting <09:00): false (meeting at 09:30)
   - **Composite condition (a AND b AND c)**: false (a is false)

3. Select hotel based on first true condition:
   - None of the conditions are true, so apply default.

4. Default hotel selection:
   - Songting Hotel (remaining option not mapped to any condition).

## Cautions
- Ensure conditions are evaluated in the correct order (d → a → composite).
- Default hotel depends on which three conditions are active in the instance.
- Avoid assuming condition mappings not explicitly stated in retrieved skills.

Current observations and environment feedback always override this skill.