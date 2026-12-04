# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined conditions (a, c, d, e, b, f) in a fixed priority order to determine the appropriate contract hotel, with fallback to a default option if no conditions are met.

## Possible Strategies
Evaluate conditions in the strict order: a > c > d > e > b > f. Use the first true condition to select the hotel. If all conditions are false, apply the default rule.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Provides the hierarchical framework for condition evaluation.
- hotel-selection-condition-framework: Defines the ordered priority for condition evaluation.
- HT-ht05-h12: Maps fact combinations to hotel selection logic, showing that when a is true, Yunbo Hotel is selected.
- HT-ht05-h17: Confirms that when condition a is true (meeting before 09:00), Yunbo Hotel is the correct selection.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date and arrival time.
   - Meeting schedule on the day after check-in.
   - Travel mode (intercity leg).
   - Group size (number of travelers).
   - Lead guest's first visit status.

2. **Evaluate conditions in order**:
   - **a**: Meeting starts strictly before 09:00 on the morning after check-in. (True if meeting is at 08:45)
   - **c**: Booking covers at least three consecutive nights. (False for one-night stay)
   - **d**: Arrival at or after 22:00 on the check-in date. (False for 20:40 arrival)
   - **e**: Lead guest's first visit to the destination. (False, as guest has visited before)
   - **b**: Final intercity leg is a train. (False, as final leg is metro, not train)
   - **f**: At least two people on the trip. (False, only lead guest is traveling)

3. **Select hotel based on first true condition**:
   - If **a** is true, select **Yunbo Hotel** (as per HT-ht05-h17).
   - If all conditions are false, apply default rule (not explicitly stated but inferred from examples).

## Cautions
- Requires explicit condition-to-hotel mappings not provided in the task definition.
- Assumes standard fact-to-condition alignment not explicitly stated.
- Default hotel selection depends on unstated mappings, but historical examples suggest Yunbo Hotel may be default in some cases.

Current observations and environment feedback always override this skill.