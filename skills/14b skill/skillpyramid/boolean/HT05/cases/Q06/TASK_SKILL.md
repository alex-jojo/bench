# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel Selection based on six predefined conditions (a-f) in a fixed priority order with fallback to a default option.

## Possible Strategies
Evaluate conditions in priority order (a > c > d > e > b > f). Use the first true condition to select the hotel. If no conditions are met, use the default hotel.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Conditions must be evaluated in strict order (a > c > d > e > b > f). The first true condition determines the hotel.
- HT-ht05-h12: When e (first visit) and f (group size ≥2) are true, the third condition (e AND f) maps to Songting Hotel. However, some instances show the default (Yunbo) being used when all conditions fail.
- hotel-selection-framework: Default hotel is typically Qinglan Hotel, but examples show Yunbo as default in some cases.

## Execution Checklist
1. **Parse trip details** to extract facts (a-f):
   - a: Meeting starts before 09:00 the morning after check-in? (False, meeting at 14:00)
   - c: Booking covers ≥3 consecutive nights? (False, 1 night)
   - d: Arrival at or after 22:00 on check-in date? (False, arrival at 20:40)
   - e: First visit to the city? (True)
   - b: Final intercity leg is a train? (False, flight + metro)
   - f: At least two people? (True, 3 travelers)

2. **Evaluate conditions in order**:
   - a: False
   - c: False
   - d: False
   - e: True
   - b: False
   - f: True

3. **Map true condition to hotel**:
   - e AND f are true (first visit + group size ≥2). Based on HT-ht05-h12, this maps to **Songting Hotel**.

4. **Use default if all conditions fail**:
   - Not applicable here, as e AND f are true.

## Cautions
- Must strictly follow condition evaluation order (a > c > d > e > b > f).
- Arrival time comparisons require local time zone awareness.
- Interpreting "intercity leg" requires distinguishing between local and long-distance travel.
- First-time visitor status may affect condition priority.

Current observations and environment feedback always override this skill.