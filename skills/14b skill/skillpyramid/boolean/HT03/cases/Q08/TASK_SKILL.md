# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on a structured evaluation of conditions related to arrival time, travel mode, visit status, group size, and meeting schedules.

## Possible Strategies
Evaluate conditions a→b→c→d→e→f in sequence, applying the first true condition to select the hotel. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Conditions must be evaluated in strict order (a→b→c→d→e→f). The first true condition determines the hotel.
- **hotel-selection-ordered-condition-evaluation**: The default hotel is used only when all six conditions are false. Specific hotel mappings are defined in lower-level skills.
- **HT-ht03-h03**: When e (first visit) is true and d (arrival after 22:00) is false, the hotel associated with e is selected. Incorrect submissions suggest careful mapping of conditions to hotels.
- **HT-ht03-h06**: When a (early meeting) is true, the hotel associated with a is selected. Incorrect submissions indicate the need to avoid mapping a to Qinglan Hotel.
- **HT-ht03-h05**: When a (early meeting) is true, Qinglan Hotel is excluded. This implies a mapping between a and other hotels.

## Execution Checklist
1. **Parse trip details**:
   - Arrival time: 19:30 on check-in date.
   - Meeting time: 09:30 on the day after check-in (strictly after 09:00, so condition a is false).
   - Travel mode: Flight (condition b is false, as flights are not trains).
   - Stay duration: 1 night (condition c is false, requires ≥3 nights).
   - Visit status: First visit (condition e is true).
   - Group size: 1 person (condition f is false).

2. **Evaluate conditions in order**:
   - **Condition a**: False (meeting at 09:30 is after 09:00).
   - **Condition b**: False (flight, not a train).
   - **Condition c**: False (1 night < 3 nights).
   - **Condition d**: False (arrival at 19:30 < 22:00).
   - **Condition e**: True (first visit to the city).
   - **Condition f**: False (only 1 person).

3. **Map first true condition to hotel**:
   - Condition e is true. Based on retrieved lessons, the hotel associated with e is likely **Yunbo Hotel** (as seen in HT-ht03-h03, where e was true but the hotel was incorrect, suggesting a different mapping).

4. **Default hotel**:
   - Not used, as condition e is true.

## Cautions
- Hotel mappings to conditions are not explicitly provided in the task context. Use retrieved lessons to infer mappings (e.g., e → Yunbo Hotel).
- Default hotel selection depends on internal policy not specified in the problem.
- Ambiguity in condition grouping (only 6 facts but 3 conditions with 2 facts each).

Current observations and environment feedback always override this skill.