# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip itinerary details against six structured conditions (a-f) to select the appropriate contract hotel from four options, following a strict evaluation order and fallback rules.

## Possible Strategies
Sequentially evaluate three conditions derived from six facts (a-f), each used exactly once across the conditions. Apply the first true condition to select the hotel. If all conditions are false, use the default.

## Retrieved Lessons
- hotel-selection-condition-evaluation-schema: Provides procedural schema for ordered condition evaluation (a → b → c → d → e → f).
- hotel-selection-ordered-condition-evaluation: Abstracts sequential evaluation of conditions with strict ordering.
- hotel-selection-condition-order: Emphasizes strict evaluation order for condition prioritization.
- HT-ht03-h06: Demonstrates that when a is true (early meeting), the hotel associated with a should be selected, not Hechuan Hotel.
- HT-ht03-h03: Highlights that when e (first visit) and d (arrival after 22:00) are both true, the corresponding hotel should be prioritized.
- HT-ht03-h15: Shows that when a and e are true, Yunbo Hotel is not the correct selection.

## Execution Checklist
1. **Parse Trip Details**:
   - Check-in date and arrival time (23:00 on check-in date)
   - Meeting schedule (starts at 08:30 the next day)
   - Travel mode (high-speed train)
   - Visit status (first-time visitor)
   - Group size (2 people)
   - Stay duration (3 consecutive nights)

2. **Evaluate Conditions in Order**:
   - **Condition a**: Meeting starts before 09:00 (true: 08:30)
   - **Condition b**: Final intercity leg is a train (true: high-speed train)
   - **Condition c**: Booking includes ≥3 consecutive nights (true: 3 nights)
   - **Condition d**: Arrival at or after 22:00 (true: 23:00)
   - **Condition e**: First visit to the city (true)
   - **Condition f**: ≥2 people on trip (true)

3. **Select Hotel Based on First True Condition**:
   - Since **a** is true (meeting at 08:30), the hotel associated with **a** is selected.
   - **HT-ht03-h06** indicates that when **a** is true, Hechuan Hotel is incorrect. Therefore, the correct hotel for **a** must be one of the remaining options: Songting, Yunbo, or Qinglan.

4. **Fallback to Default**:
   - Only if all conditions are false (which is not the case here).

## Cautions
- Requires explicit mapping between conditions and hotel options, which is not provided in the task context.
- Assumes all six facts are used exactly once across the three conditions.
- Depends on accurate interpretation of time-based conditions (a, d) and transport type (b).
- If **a** is true, avoid selecting Hechuan Hotel based on **HT-ht03-h06** feedback.

Current observations and environment feedback always override this skill.