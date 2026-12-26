# Hotel Selection Based on Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Hotel Selection based on pre-defined logical conditions involving arrival time, travel method, stay duration, and visit status.

## Possible Strategies
Evaluate three ordered conditions (a → b → c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply the default selection.

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Ordered conditional evaluation framework.
- **HT-ht04-abstract**: Structured conditional evaluation logic.
- **HT-ht04-h05**: Arrival time (d) and consecutive nights (c) evaluation.
- **HT-ht04-h03**: Train arrival (b) and consecutive nights (c) mapping to Songting Hotel.
- **HT-ht04-h12**: Default hotel selection when all conditions are false.

## Execution Checklist
1. **Parse trip facts**:
   - a: Meeting starts before 09:00 on the morning after check-in (False, meeting at 09:30).
   - b: Final intercity leg is a train (False, flight used).
   - c: Booking covers at least three consecutive nights (True, 3 nights).
   - d: Arrival after 22:00 on check-in date (True, arrival at 23:00).
   - e: First visit to destination (True).
   - f: At least two people on trip (False, only lead guest).

2. **Evaluate conditions in order**:
   - **Condition a**: False (meeting starts after 09:00).
   - **Condition b**: False (flight used, not a train).
   - **Condition c**: True (3 consecutive nights).

3. **Map first true condition to hotel**:
   - Condition c (≥3 nights) maps to **Qinglan Hotel** (based on HT-ht04-h05 and HT-ht04-h03).

4. **Default selection**:
   - Not applicable, as condition c is true.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).
- Ensure each of the six facts (a-f) is used exactly once across conditions.
- Default hotel is only applied when all conditions are explicitly false.
- Specific hotel mappings depend on the company's policy and may vary per instance.

Current observations and environment feedback always override this skill.